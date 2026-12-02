import sqlite3
from pathlib import Path
import requests

# Source API address
SOURCE_BASE_URL = "http://127.0.0.1:5001"

# Unified database location
DB_PATH = Path(__file__).with_name("unified_pos.db")

# Required SKU prefix
SKU_PREFIX = "SPTBG-"


# STEP 1: EXTRACT
def extract(endpoint):
    response = requests.get(f"{SOURCE_BASE_URL}/{endpoint}", timeout=10)

    response.raise_for_status()

    records = response.json()

    if not isinstance(records, list):
        raise ValueError("Expected a list of records")

    return records


# STEP 2: TRANSFORM
def transform(record, source_type):
    transformed = dict(record)

    if "sku_id" not in transformed:
        raise ValueError("Missing sku_id")

    if transformed["sku_id"] is None:
        raise ValueError("sku_id cannot be empty")

    # Convert integer SKU to string and add prefix.
    transformed["sku_id"] = SKU_PREFIX + str(transformed["sku_id"])

    transformed["source_type"] = source_type

    return transformed


# STEP 3: LOAD
def load(records, table_name):
    if table_name not in ["items", "orders"]:
        raise ValueError("Invalid destination table")

    columns = [
        "id",
        "sku_id",
        "sku_name",
        "quantity",
        "unit_price",
        "total_price",
        "currency",
        "status",
        "created_at",
        "transaction_date",
        "source_type",
    ]

    column_names = ", ".join(columns)
    placeholders = ", ".join(["?"] * len(columns))

    with sqlite3.connect(DB_PATH) as connection:
        # Clear old records before loading new ones.
        connection.execute(f"DELETE FROM {table_name}")

        for record in records:
            values = [record.get(column) for column in columns]

            connection.execute(
                f"""
                INSERT INTO {table_name}
                ({column_names})
                VALUES ({placeholders})
                """,
                values,
            )


# RUN THE COMPLETE ETL PIPELINE
def run_pipeline():
    for collection in ["items", "orders"]:
        print(f"Extracting {collection}...")

        extracted_records = extract(collection)

        print(f"Transforming {collection}...")

        transformed_records = [
            transform(record, collection) for record in extracted_records
        ]

        print(f"Loading {collection}...")

        load(transformed_records, collection)

        print(f"Successfully loaded {len(transformed_records)} {collection} records.")


if __name__ == "__main__":
    run_pipeline()
