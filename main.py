from extract import extract
from transform import transform


def main():
    raw_data = extract()

    records = transform(raw_data)

    print(records[0])
    print("Total records:", len(records))


if __name__ == "__main__":
    main()


