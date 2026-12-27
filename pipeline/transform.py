import json


def transform(data):

    params = data["search_parameters"]
    metadata = data["search_metadata"]

    search = {
        "search_id": metadata["id"],
        "origin": params["departure_id"],
        "departure_date": params["outbound_date"],
        "return_date": params["return_date"],
        "currency": params["currency"],
        "collected_at": metadata["created_at"]
    }

    records = []

    for destination in data.get("destinations", []):

        if destination.get("flight_price") is None:
            continue

        record = {
            "search_id": search["search_id"],
            "destination_id": destination["destination_id"],
            "destination": destination["name"],
            "airport": (destination.get("destination_airport") or {}).get("code"),
            "country": destination.get("country"),
            "price": destination["flight_price"],
            "airline": destination.get("airline"),
            "stops": destination.get("number_of_stops")
        }

        records.append(record)

    return search, records

if __name__ == "__main__":
    import json
    from pprint import pprint

    with open("response.json", "r") as file:
        data = json.load(file)

    search, records = transform(data)

    pprint(search)
    pprint(records[:3])

    print("Total records:", len(records))