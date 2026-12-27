import os
import psycopg
from dotenv import load_dotenv

load_dotenv()


def get_connection():

    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        sslmode=os.getenv("DB_SSLMODE", "prefer"),
        sslrootcert=os.getenv("DB_SSLROOTCERT")
    )

def load(search, records):
    with get_connection() as conn:
        with conn.cursor() as cur:

            cur.execute("""
                INSERT INTO flight_searches (
                    search_id, origin, departure_date,
                    return_date, currency, collected_at
                )
                VALUES (
                    %(search_id)s, %(origin)s, %(departure_date)s,
                    %(return_date)s, %(currency)s, %(collected_at)s
                )
                ON CONFLICT (search_id) DO NOTHING;
            """, search)

            cur.executemany("""
                INSERT INTO price_observations (
                    search_id, destination_id, destination,
                    airport, country, price, airline, stops
                )
                VALUES (
                    %(search_id)s, %(destination_id)s, %(destination)s,
                    %(airport)s, %(country)s, %(price)s, %(airline)s, %(stops)s
                )
                ON CONFLICT (search_id, destination_id) DO NOTHING;
            """, records)

if __name__ == "__main__":
    import json
    from transform import transform

    with open("response.json", "r") as file:
        data = json.load(file)

    search, records = transform(data)

    load(search, records)

    print("Loading completed")