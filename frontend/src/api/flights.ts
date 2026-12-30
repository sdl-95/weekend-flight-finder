import type { FlightDeal, Weekend } from "../types";

export async function fetchDeals(
    maxPrice: number,
    signal: AbortSignal,
    departureDate?: string,
    returnDate?: string
): Promise<FlightDeal[]> {

    const params = new URLSearchParams({
        limit: "20",
        max_price: String(maxPrice)
    });

    if (departureDate) {
        params.set("departure_date", departureDate);
    }

    if (returnDate) {
        params.set("return_date", returnDate);
    }

    const response = await fetch(
        `/api/deals?${params.toString()}`,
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