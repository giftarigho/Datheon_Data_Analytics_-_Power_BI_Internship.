-- How many unique customers placed orders?

SELECT
    COUNT(DISTINCT "Customer ID") AS Unique_Customers
FROM sales;