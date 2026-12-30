import type { FlightDeal, Weekend } from "../types";

export async function fetchDeals(
    maxPrice: number,
    signal: AbortSignal
): Promise<FlightDeal[]> {

    const response = await fetch(
        `/api/deals?limit=20&max_price=${maxPrice}`,
        { signal }
    );

    if (!response.ok) {
        throw new Error("Failed to fetch deals");
    }

    return await response.json();
}

export async function fetchWeekends(
    signal: AbortSignal
): Promise<Weekend[]> {

    const response = await fetch(
        "/api/weekends",
        { signal }
    );

    if (!response.ok) {
        throw new Error("Failed to fetch weekends");
    }

    return await response.json();
}