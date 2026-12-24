import json

with open("response.json", "r") as file:
    data = json.load(file)

def transform(data):
    records = []

    for destination in data.get("destinations", []):

        if destination.get("flight_price") is None:
            continue

        record = {
            "origin": "CPH",
            "destination": destination.get("name"),
            "airport": destination.get("destination_airport", {}).get("code"),
            "country": destination.get("country"),
            "departure_date": destination.get("start_date"),
            "return_date": destination.get("end_date"),
            "price": destination.get("flight_price"),
            "currency": data["search_parameters"]["currency"],
            "airline": destination.get("airline"),
            "stops": destination.get("number_of_stops"),
            "collected_at": data["search_metadata"]["created_at"]
        }

        records.append(record)

    return records

if __name__ == "__main__":
    import json

    with open("response.json", "r") as file:
        data = json.load(file)

    records = transform(data)

    print(records[0])
    print("Total records:", len(records))