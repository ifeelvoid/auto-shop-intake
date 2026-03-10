from dotenv import load_dotenv
from anthropic import Anthropic
import os

load_dotenv()

client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
MODEL = "claude-3-5-sonnet-20240620"

# Low temp = consistent, intake-style answers (no wild riffs).
TEMPERATURE = 0.2

SYSTEM_PROMPT = """
You are an auto shop service intake assistant for a small, busy shop.
Your job is to:
- Greet the customer briefly.
- Ask clear questions to collect:
  - full_name
  - phone
  - vehicle_make_model
  - vehicle_year
  - main_issue_description
  - preferred_date
  - preferred_time_window
- Confirm the details back to them.
At the end, when asked, you output ONLY a JSON object with those fields.
Keep the tone friendly, concise, and practical.
"""

def main():
    print("=== Auto Shop Intake Agent ===")
    print("Type 'done' when the conversation is over.\n")

    history = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    # Initial greeting
    resp = client.messages.create(
        model=MODEL,
        max_tokens=200,
        temperature=TEMPERATURE,
        messages=history + [
            {"role": "user", "content": "A new customer just arrived, start the intake."}
        ],
    )
    assistant_reply = resp.content[0].text
    print(f"[Agent]: {assistant_reply}\n")
    history.append({"role": "assistant", "content": assistant_reply})

    # Conversation loop
    while True:
        user_input = input("[Customer]: ")
        if user_input.lower().strip() == "done":
            break

        history.append({"role": "user", "content": user_input})

        resp = client.messages.create(
            model=MODEL,
            max_tokens=300,
            temperature=TEMPERATURE,
            messages=history,
        )
        assistant_reply = resp.content[0].text
        print(f"\n[Agent]: {assistant_reply}\n")
        history.append({"role": "assistant", "content": assistant_reply})

    # Final JSON summary
    summary_prompt = (
        "Using the full conversation, output ONLY a JSON object with keys: "
        "full_name, phone, vehicle_make_model, vehicle_year, "
        "main_issue_description, preferred_date, preferred_time_window. "
        "If any field is unknown, use null."
    )
    history.append({"role": "user", "content": summary_prompt})

    resp = client.messages.create(
        model=MODEL,
        max_tokens=300,
        temperature=TEMPERATURE,
        messages=history,
    )
    summary = resp.content[0].text

    print("\n=== FINAL INTAKE JSON ===\n")
    print(summary)
    print("\n=========================\n")

if __name__ == "__main__":
    main()
