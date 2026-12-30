-- What is the average sales value per transaction?
SELECT
    ROUND(AVG("Sales"), 2) AS Average_Sales
FROM sales;