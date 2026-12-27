from fastapi import FastAPI

app = FastAPI(title="Weekend Flight Finder API")


@app.get("/health")
def health():
    return {"status": "ok"}