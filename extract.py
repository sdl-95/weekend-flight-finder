import os
import requests
from dotenv import load_dotenv

load_dotenv()


def extract(departure_date, return_date):
    url = "https://serpapi.com/search"

    params = {
        "engine": "google_travel_explore",
        "departure_id": "CPH",
        "arrival_area_id": "/m/02j9z",
        "outbound_date": departure_date,
        "return_date": return_date,
        "type": 1,
        "currency": "EUR",
        "api_key": os.getenv("SERPAPI_API_KEY")
    }

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    return response.json()
