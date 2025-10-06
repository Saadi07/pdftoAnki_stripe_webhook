import os
from pathlib import Path
from dotenv import load_dotenv
import json
# Loading Enviornment Vairables
dotenv_path = Path('./config/.env')
load_dotenv(dotenv_path=dotenv_path)

STRIPE_API_KEY = os.getenv("STRIPE_API_KEY_TEST")
PAYMENT_PLANS = json.loads(os.getenv("PAYMENT_PLANS"))
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")


