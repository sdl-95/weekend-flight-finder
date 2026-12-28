from psycopg.rows import dict_row
from db import get_connection

def get_weekends(currency="EUR"):
    """
    Retrieve available upcoming travel weekends.
    """

    query = """
        SELECT DISTINCT departure_date, return_date
        FROM flight_searches
        WHERE origin = 'CPH'
          AND currency = %s
          AND departure_date >= CURRENT_DATE
        ORDER BY departure_date, return_date;
    """

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, (currency,))
            return cur.fetchall()

def get_destinations(currency="EUR"):
    """
    Retrieve destinations from the latest upcoming searches.
    """

    query = """
        WITH ranked_searches AS (
            SELECT *,
                ROW_NUMBER() OVER (
                    PARTITION BY departure_date, return_date
                    ORDER BY collected_at DESC, search_id DESC
                ) AS rn
            FROM flight_searches
            WHERE origin = 'CPH'
              AND currency = %s
              AND departure_date >= CURRENT_DATE
        )
        SELECT DISTINCT
            p.destination_id,
            p.destination,
            p.country
        FROM ranked_searches s
        JOIN price_observations p
            ON s.search_id = p.search_id
        WHERE s.rn = 1
        ORDER BY p.country, p.destination;
    """

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, (currency,))
            return cur.fetchall()

def get_deals(
    limit=20,
    currency="EUR",
    departure_date=None,
    return_date=None,
    max_price=None,
    country=None,
    destination=None
):
    """
    Retrieve the cheapest upcoming flight deals,
    with optional filters.
    """

    query = """
        WITH ranked_searches AS (
            SELECT *,
                ROW_NUMBER() OVER (
                    PARTITION BY departure_date, return_date
                    ORDER BY collected_at DESC, search_id DESC
                ) AS rn
            FROM flight_searches
            WHERE origin = 'CPH'
              AND currency = %(currency)s
              AND departure_date >= CURRENT_DATE
              AND (
                  %(departure_date)s::date IS NULL
                  OR departure_date = %(departure_date)s
              )
              AND (
                  %(return_date)s::date IS NULL
                  OR return_date = %(return_date)s
              )
        )
        SELECT
            s.origin,
            s.departure_date,
            s.return_date,
            p.destination_id,
            p.destination,
            p.airport,
            p.country,
            p.price,
            s.currency,
            p.airline,
            p.stops,
            s.collected_at
        FROM ranked_searches s
        JOIN price_observations p
            ON s.search_id = p.search_id
        WHERE s.rn = 1
          AND (
              %(max_price)s::numeric IS NULL
              OR p.price <= %(max_price)s
          )
          AND (
              %(country)s::text IS NULL
              OR LOWER(p.country) = LOWER(%(country)s)
          )
          AND (
              %(destination)s::text IS NULL
              OR LOWER(p.destination) = LOWER(%(destination)s)
          )
        ORDER BY p.price ASC
        LIMIT %(limit)s;
    """

    params = {
        "limit": limit,
        "currency": currency,
        "departure_date": departure_date,
        "return_date": return_date,
        "max_price": max_price,
        "country": country,
        "destination": destination
    }

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, params)
            return cur.fetchall()


def get_price_history(destination_id, departure_date, return_date,
                      currency="EUR"):
    """
    Retrieve historical price observations for a particular trip.
    """

    query = """
        SELECT
            p.destination,
            s.collected_at,
            p.price,
            s.currency,
            p.airline,
            p.airport,
            p.stops
        FROM flight_searches s
        JOIN price_observations p
            ON s.search_id = p.search_id
        WHERE s.origin = 'CPH'
          AND p.destination_id = %s
          AND s.departure_date = %s
          AND s.return_date = %s
          AND s.currency = %s
        ORDER BY s.collected_at ASC;
    """

    with get_connection() as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(query, (
                destination_id,
                departure_date,
                return_date,
                currency
            ))
            return cur.fetchall()



