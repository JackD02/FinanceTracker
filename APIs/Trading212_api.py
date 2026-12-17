import os
import requests
from dotenv import load_dotenv

import base64

load_dotenv()


'''  WORKING API CALLS FOR T212

/equity/account/summary - Overall Summary of information

/equity/positions - Current positions on all owned stocks



'''
class Trading:

    def __init__(self):
        self.api_key = os.getenv("T212_API_KEY")
        self.api_secret = os.getenv("T212_API_SECRET")

        self.base_url = "https://live.trading212.com/api/v0" 

        credentials_string = f"{self.api_key}:{self.api_secret}"
        encoded_credentials = base64.b64encode(credentials_string.encode('utf-8')).decode('utf-8')

        self.auth_header = f"Basic {encoded_credentials}"

    def get_cash_balance(self): # Displays Current cash balance, currency, available cash to trade 
        url = f"{self.base_url}/equity/positions"

        headers = {"Authorization": self.api_key}

        response = requests.get(url, auth=(self.api_key, self.api_secret), timeout = 15, allow_redirects=False)  #headers=headers,

        #print("Requested URL:", url)
        #print("Status:", response.status_code)
        #print("Redirect:", response.headers.get("Location"))
        #print("Response:", response.text[:500])

        response.raise_for_status()

        if response.status_code == 200:
            return response.json()


    def get_investments(self):
        url = f"{self.base_url}/equity/positions"

        response = requests.get(url, auth=(self.api_key, self.api_secret), timeout = 15, allow_redirects=False)

        response.raise_for_status()

        if response.status_code == 200:
            return response.json()