import { useState, useEffect } from "react";
import type { FlightDeal } from "../types";
import { fetchDeals } from "../api/flights";

export function useDeals(maxPrice: number) {
    const [deals, setDeals] = useState<FlightDeal[]>([]);
    const [error, setError] = useState("");

    useEffect(() => {
        const controller = new AbortController();

        async function loadDeals() {
            try {
                setError("");

                const data = await fetchDeals(
                    maxPrice,
                    controller.signal
                );

                setDeals(data);
            } catch (error) {
                if (!controller.signal.aborted) {
                    setError("Failed to fetch deals");
                }
            }
        }

        loadDeals();

        return () => controller.abort();
    }, [maxPrice]);

    return { deals, error };
}