import { useState, useEffect } from "react";
import type { Weekend } from "../types";
import { fetchWeekends } from "../api/flights";

export function useWeekends() {
    const [weekends, setWeekends] = useState<Weekend[]>([]);

    useEffect(() => {
        const controller = new AbortController();

        async function loadWeekends() {
            try {
                const data = await fetchWeekends(controller.signal);
                setWeekends(data);
            } catch (error) {
                if (!controller.signal.aborted) {
                    console.error(error);
                }
            }
        }

        loadWeekends();

        return () => controller.abort();
    }, []);

    return weekends;
}