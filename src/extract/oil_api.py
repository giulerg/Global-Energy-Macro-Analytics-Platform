import requests
import os
from dotenv import load_dotenv

class OilAPI:
    def __init__(self, env_path: str = ".env"):
        load_dotenv(env_path)

        self.api_key = os.getenv('OIL_PRICE_API_KEY')  
        self.base_url = os.getenv('OIL_PRICE_API_URL')
        self.params = {
            "by_code": os.getenv('OIL_PRICE_API_BY_CODE')
        }

        if not self.api_key or not self.base_url or not self.params["by_code"]:
             raise ValueError("Отсутствуют переменные для подключения к OilAPI")
         

 