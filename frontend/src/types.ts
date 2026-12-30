export type FlightDeal = {
    destination_id: string;
    destination: string;
    departure_date: string;
    return_date: string;
    price: number;
    currency: string;
};

export type Weekend = {
    departure_date: string;
    return_date: string;
};