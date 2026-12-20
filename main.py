import os
import requests
from dotenv import load_dotenv
import json

load_dotenv()

url = "https://serpapi.com/search"

params = {
    "engine": "google_travel_explore",
    "departure_id": "CPH",
    "arrival_area_id": "/m/02j9z",  #Europe
    "outbound_date": "2027-01-08",
    "return_date": "2027-01-10",
    "type": 1,  #Round trip
    "currency": "EUR",
    "api_key": os.getenv("SERPAPI_API_KEY")
}

response = requests.get(url, params = params, timeout=60)

response.raise_for_status()

data = response.json()

with open("response.json", "w") as file:
    json.dump(data, file, indent=4)


