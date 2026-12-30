import { useState, useEffect } from "react";
import type { FlightDeal} from "./types";
import FlightCard from "./components/FlightCard";
import { fetchDeals} from "./api/flights";
import { useWeekends } from "./hooks/useWeekends";
import { useDeals } from "./hooks/useDeals";


function App() {

    const [maxPrice, setMaxPrice] = useState<number>(100);
    const weekends = useWeekends();
    const { deals, error } = useDeals(maxPrice);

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

            <p>Available weekends: {weekends.length}</p>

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