import logging
from src.ingest import ingest_csv
from validate import validate_schema
from transform import clean_data
from load import load_to_db

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    logging.info("ETL pipeline started")

    df = ingest_csv("data/online_retail.csv")
    df = validate_schema(df)
    df = clean_data(df)
    load_to_db(df)

    logging.info(f"Pipeline completed. Rows loaded: {len(df)}")

if __name__ == "__main__":
    main()
