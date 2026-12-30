import { useState} from "react";
import FlightCard from "./components/FlightCard";
import { useWeekends } from "./hooks/useWeekends";
import { useDeals } from "./hooks/useDeals";


function App() {

    const [maxPrice, setMaxPrice] = useState<number>(100);
    const [selectedWeekend, setSelectedWeekend] = useState("");

    const weekends = useWeekends();

    const weekend = weekends.find(
        (w) => w.departure_date === selectedWeekend
    );

    const { deals, error } = useDeals(
        maxPrice,
        weekend?.departure_date,
        weekend?.return_date
    );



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

            <label>
                Weekend:

                <select
                    value={selectedWeekend}
                    onChange={(event) => setSelectedWeekend(event.target.value)}
                >
                    <option value="">All weekends</option>

                    {weekends.map((weekend) => (
                        <option
                            key={weekend.departure_date}
                            value={weekend.departure_date}
                        >
                            {weekend.departure_date} — {weekend.return_date}
                        </option>
                    ))}
                </select>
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