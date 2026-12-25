from extract import extract
from transform import transform
from load import load


def main():
    raw_data = extract()

    search, records = transform(raw_data)

    load(search, records)

    print("ETL pipeline completed successfully")
    print("Price observations processed:", len(records))


if __name__ == "__main__":
    main()
