
# ETL Pipeline Reflection

For this assignment, I worked on creating a source API, a unified API, and an ETL pipeline to transfer item and order information between them. I started by retrieving the original records, then worked on changing the SKU identifiers before saving them into the unified database. The biggest change was converting the integer SKU values into strings and adding the SPTBG- prefix to both items and orders.

One thing that surprised me was that changing the database model alone was not enough. I also had to make sure the transformation happened before the information was loaded into the database. As I worked through the code, I started understanding how extraction, transformation, and loading each play a different role. I also learned why the original source API should remain unchanged when the unified system needs a different data format.

The expected results are values such as SPTBG-1 and SPTBG-74. I would like to learn more about connecting multiple APIs and handling larger amounts of data.

## Curl Test Results

Source API:
- Items: Expected to return integer SKU values.
- Orders: Expected to return integer SKU values.

Unified API:
- Items: Expected to return SPTBG-1.
- Orders: Expected to return SPTBG-74.

Update these results after running the curl commands and confirming the actual responses.
