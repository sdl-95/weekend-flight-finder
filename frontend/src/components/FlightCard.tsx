import type { FlightDeal } from "../types";

export default function FlightCard(props: FlightDeal) {
    return (
        <div className="flight-card">
            <h2>{props.destination}</h2>

            <p>
                {props.departure_date} — {props.return_date}
            </p>

            <p>
                {props.price} {props.currency}
            </p>
        </div>
    );
}