-- Run in the SQL analytics endpoint of meridian_lh (Part C checkpoint)
SELECT COUNT(*)                 AS [Rows],
       SUM(LineTotal)           AS Revenue,
       SUM(LineCost)            AS Cost,
       SUM(LineMargin)          AS Margin,
       COUNT(DISTINCT OrderID)  AS Orders,
       SUM(Quantity)            AS Units
FROM dbo.gold_fact_sales;
-- 169502 | 50613219.96 | 27320441.90 | 23292778.06 | 108695 | 210224

SELECT 'gold_dim_product' AS T, COUNT(*) AS N FROM dbo.gold_dim_product
UNION ALL SELECT 'gold_dim_store',    COUNT(*) FROM dbo.gold_dim_store
UNION ALL SELECT 'gold_dim_customer', COUNT(*) FROM dbo.gold_dim_customer
UNION ALL SELECT 'gold_dim_date',     COUNT(*) FROM dbo.gold_dim_date
UNION ALL SELECT 'silver_products',   COUNT(*) FROM dbo.silver_products
UNION ALL SELECT 'bronze_sales',      COUNT(*) FROM dbo.bronze_sales;
-- 343 | 40 | 24000 | 1826 | 343 | 169502

-- Fiscal-year check through the date dimension
SELECT d.FiscalYear, SUM(f.LineTotal) AS Revenue, COUNT(*) AS Lines
FROM dbo.gold_fact_sales f
JOIN dbo.gold_dim_date d ON f.OrderDate = d.[Date]
GROUP BY d.FiscalYear ORDER BY d.FiscalYear;
-- FY2026 = 12961664.15 (43,539 lines); FY2027 = 786398.48 (3,201 lines, October 2026 only)

-- Weekend days in the date dimension
SELECT SUM(CASE WHEN IsWeekend = 1 THEN 1 ELSE 0 END) AS WeekendDays FROM dbo.gold_dim_date;
-- 522
