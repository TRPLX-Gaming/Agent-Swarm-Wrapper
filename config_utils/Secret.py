import os
from dotenv import load_dotenv

load_dotenv()

class Secret:
    def __init__(self):
        self.DB_URL = os.getenv('DB_URL')
        self.GROQ_API_KEY = os.getenv('GROQ_API_KEY')
        self.MISTRAL_API_KEY = os.getenv('MISTRAL_API_KEY')


secret = Secret()