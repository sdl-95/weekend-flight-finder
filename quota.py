import os
import requests
from dotenv import load_dotenv

load_dotenv()


def get_remaining_credits():
    url = "https://serpapi.com/account.json"

    params = {
        "api_key": os.getenv("SERPAPI_API_KEY")
    }

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()

    data = response.json()

    return data["plan_searches_left"]


if __name__ == "__main__":
    print("Remaining credits:", get_remaining_credits())