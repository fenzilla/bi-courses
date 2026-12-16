-- Desktop-only path: Custom SQL against shared-data/data/database/meridian.db (SQLite)
-- Result: 2,214 rows; SUM(Revenue) = 50,613,219.96; SUM(Orders) = 108,695
SELECT
    StoreID,
    date(OrderDate, 'start of month')  AS Month,
    SUM(LineTotal)                     AS Revenue,
    COUNT(DISTINCT OrderID)            AS Orders
FROM Sales
GROUP BY StoreID, date(OrderDate, 'start of month')
