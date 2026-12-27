CREATE TABLE IF NOT EXISTS flight_searches (
    search_id TEXT PRIMARY KEY,
    origin VARCHAR(3) NOT NULL,
    departure_date DATE NOT NULL,
    return_date DATE NOT NULL,
    currency VARCHAR(3) NOT NULL,
    collected_at TIMESTAMPTZ NOT NULL
);

CREATE TABLE IF NOT EXISTS price_observations (
    search_id TEXT REFERENCES flight_searches(search_id),
    destination_id TEXT,
    destination TEXT NOT NULL,
    airport VARCHAR(3),
    country TEXT,
    price NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    airline TEXT,
    stops SMALLINT CHECK (stops >= 0),

    PRIMARY KEY (search_id, destination_id)
);