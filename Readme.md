
# UNIFIED-API-POS-DATA-TRANSFORMATION

## Project Overview

This project demonstrates a multi-serialized ETL pipeline using a Fake Trillionaire E-Commerce API.

The purpose of the assignment is to retrieve item and order records from a source API, transform the SKU identifiers, and load the updated information into a unified database.

## Project Files

- source_api.py: Provides the original item and order data.
- unified_api.py: Creates the unified database and API.
- etl_pipeline.py: Extracts, transforms, and loads the data.
- test_etl.py: Tests the SKU transformation.
- requirements.txt: Lists the required Python packages.
- reflection.md: Includes my assignment reflection.

## Transformation Requirements

The source API originally sends sku_id as an integer.

The unified database stores sku_id as a string in both the items and orders tables.

During transformation, the integer is converted to a string and the prefix SPTBG- is added.

Examples:

- 1 becomes SPTBG-1
- 74 becomes SPTBG-74
- 75 becomes SPTBG-75

The source API remains unchanged.

## Installation

Install the required packages:

pip install -r requirements.txt

## Running the Project

Open three separate terminals.

Terminal 1:

python source_api.py

Terminal 2:

python unified_api.py

Terminal 3:

python etl_pipeline.py

## Testing the Source API

curl http://127.0.0.1:5001/items

curl http://127.0.0.1:5001/orders

## Testing the Unified API

curl http://127.0.0.1:5002/items

curl http://127.0.0.1:5002/orders

The unified API should return SKU values with
the SPTBG- prefix.

## Running Automated Tests

python -m unittest test_etl.py -v

## Conclusion

This project demonstrates how an ETL pipeline can
transform data between APIs while maintaining
different data formats between the original source
and a unified database.
