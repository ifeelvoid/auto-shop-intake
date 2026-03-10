# Auto Shop Intake Agent (Claude)  
  
Small terminal-based intake assistant for auto repair shops.  
  
## What it does  
  
- Greets the customer and asks for:  
    - full name  
    - phone  
    - vehicle make/model  
    - vehicle year  
    - main issue  
    - preferred date and time window  
- Holds a short back-and-forth conversation.  
- Outputs a clean JSON payload with the final intake data, ready for a CRM or Zap.  
  
## Tech  
  
- Python 3  
- Anthropic Claude API (==claude-3-5-sonnet-20240620==)  
- ==python-dotenv== + ==anthropic== SDK  
  
## Setup  
  
```
cd "/Volumes/X6 SSD/Code/AI/auto-shop-intake"  
python3 -m venv venv  
source venv/bin/activate  
pip install anthropic python-dotenv  
echo 'ANTHROPIC_API_KEY=""' > .env   # put your real key between the quotes  

```
  
## Run  
  
bash  
bash  
cd "/Volumes/X6 SSD/Code/AI/auto-shop-intake"  
cd "/Volumes/X6 SSD/Code/AI/auto-shop-intake"  
source venv/bin/activate  
source venv/bin/activate  
python3 main.py  
# Type customer responses in the terminal. Type done to end the session and see the final JSON.  
