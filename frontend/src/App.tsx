import { useState, useEffect } from "react";

type FlightDeal = {
    destination_id: string;
    destination: string;
    departure_date: string;
    return_date: string;
    price: number;
    currency: string;
};

function FlightCard(props: FlightDeal) {
    return (
        <article className="flight-card">
            <h2>{props.destination}</h2>
            <p>{props.departure_date} — {props.return_date}</p>
            <p>{props.price} {props.currency}</p>
        </article>
    );
}

function App() {
    const [deals, setDeals] = useState<FlightDeal[]>([]);
    const [error, setError] = useState("");
    const [maxPrice, setMaxPrice] = useState<number>(100);

    useEffect(() => {
        const controller = new AbortController();

        async function loadDeals() {
            try {
                const response = await fetch(
                    `/api/deals?limit=20&max_price=${maxPrice}`,
                    { signal: controller.signal }
                );

                if (!response.ok) {
                    throw new Error("Request failed");
                }

                const data: FlightDeal[] = await response.json();

                if (!controller.signal.aborted) {
                    setDeals(data);
                }
            } catch {
                if (!controller.signal.aborted) {
                    setError("Could not load flight deals.");
                }
            }
        }

        loadDeals();

        return () => controller.abort();
    }, [maxPrice]);

    return (
        <main>
            <h1>Weekend Flight Finder</h1>

            {error && <p>{error}</p>}

            <label>
                Maximum price (€):
                <input
                    type="number"
                    value={maxPrice}
                    min={0}
                    onChange={(event) => setMaxPrice(Number(event.target.value))}
                />
            </label>

            {deals.map(deal => (
                <FlightCard
                    key={`${deal.destination_id}-${deal.departure_date}-${deal.return_date}`}
                    {...deal}
                />
            ))}
        </main>
    );
}

export default App;