import os
import requests
from dotenv import load_dotenv

from main import Ui, Logic 

load_dotenv()

class Trading:

    def __init__(self):
        self.api_key = os.getenv("T212_API_KEY")
        self.api_secret = os.getenv("T212_API_SECRET")

        self.base_url = "https://live.trading212.com/api/v0" #This may need to be changed

    def get_cash_balance(self):
        url = f"{self.base_url}/equity/accounts/cash"

        response = requests.get(
            url, auth=(self.api_key, self.api_secret), timeout = 15
        )

        response.raise_for_status()

        return response.json()

    def get_investments(self):
        url = f"{self.base_url}/equity/positions"

        response = requests.get(
            url, auth=(self.api_key, self.api_secret), timeout = 15
        )

        response.raise_for_status()

        return response.json()