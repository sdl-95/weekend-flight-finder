import os
import json
from extract import extract
from transform import transform
from load import load
from dates import get_weekends
from quota import get_remaining_credits
from storage import save_raw


def main():
    remaining = get_remaining_credits()

    n = min(8, remaining)

    if n <= 0:
        print("No API credits remaining")
        return

    weekends = get_weekends(n)

    for departure, returning in weekends:

        raw_data = extract(departure, returning)

        api_key = os.environ["SERPAPI_KEY"]
        if api_key in json.dumps(raw_data): #I make sure I am not storing my API key in Azure
            raise ValueError("API key found in response")

        blob_name = save_raw(raw_data)

        print(f"Raw data saved: {blob_name}")

        search, records = transform(raw_data)

        load(search, records)




if __name__ == "__main__":
    main()
