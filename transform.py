import json

with open("response.json", "r") as file:
    data = json.load(file)

for destination in data.get("destinations", []):
    city = destination.get("name")
    price = destination.get("flight_price")
    print(city, price)