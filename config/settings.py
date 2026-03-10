import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")
API_SER_CONTACTS = os.getenv("API_SER_CONTACTS")
API_SER_EMPRESA = os.getenv("API_SER_EMPRESA")
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

API_SER_GATEKEEPER = os.getenv("API_SER_GATEKEEPER")

USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")