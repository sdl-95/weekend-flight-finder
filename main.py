from extract import extract
from transform import transform
from load import load
from dates import get_weekends
from quota import get_remaining_credits


def main():
    remaining = get_remaining_credits()

    n = min(8, remaining)

    if n <= 0:
        print("No API credits remaining")
        return

    weekends = get_weekends(n)

    for departure, returning in weekends:

        raw_data = extract(departure, returning)

        search, records = transform(raw_data)

        load(search, records)

        print(departure, returning, len(records))



if __name__ == "__main__":
    main()
