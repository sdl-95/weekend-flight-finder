from fastapi import FastAPI, Query
from db import get_connection
from queries import get_deals, get_price_history, get_weekends, get_destinations
from datetime import date
from decimal import Decimal

app = FastAPI(title="Weekend Flight Finder API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/health/db")
def database_health():
    with get_connection() as conn:
        conn.execute("SELECT 1")

    return {"database": "connected"}


@app.get("/weekends")
def weekends(currency: str = "EUR"):
    return get_weekends(currency.upper())


@app.get("/destinations")
def destinations(currency: str = "EUR"):
    return get_destinations(currency.upper())


@app.get("/deals")
def deals(
    limit: int = Query(default=20, ge=1, le=100),
    currency: str = "EUR",
    departure_date: date | None = None,
    return_date: date | None = None,
    max_price: Decimal | None = Query(default=None, ge=0),
    country: str | None = None,
    destination: str | None = None
):
    return get_deals(
        limit=limit,
        currency=currency.upper(),
        departure_date=departure_date,
        return_date=return_date,
        max_price=max_price,
        country=country,
        destination=destination
    )

@app.get("/prices/history")
def price_history(
    destination_id: str,
    departure_date: date,
    return_date: date,
    currency: str = "EUR"
):
    return get_price_history(
        destination_id,
        departure_date,
        return_date,
        currency.upper()
    )

