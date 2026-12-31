CREATE TABLE customers AS
SELECT DISTINCT
    "Customer ID",
    "Customer Name",
    Segment
FROM sales;

SELECT *
FROM customers
LIMIT 10;