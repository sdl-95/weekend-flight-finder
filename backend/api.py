from fastapi import FastAPI
from db import get_connection

app = FastAPI(title="Weekend Flight Finder API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/health/db")
def database_health():
    with get_connection() as conn:
        conn.execute("SELECT 1")

    return {"database": "connected"}