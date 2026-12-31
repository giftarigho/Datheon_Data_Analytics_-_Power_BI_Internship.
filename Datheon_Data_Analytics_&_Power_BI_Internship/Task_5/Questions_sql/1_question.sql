-- What is the total sales revenue?

SELECT
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM sales;