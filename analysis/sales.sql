-- SQL Server / AdventureWorks2022. Read-only source tables. Line grain.
SET NOCOUNT ON;
SET STATISTICS IO ON;
SET STATISTICS TIME ON;
DROP TABLE IF EXISTS #lines;
-- Currency review. Treat LineTotal and StandardCost as base units only.
SELECT r.FromCurrencyCode,r.ToCurrencyCode,COUNT_BIG(*) AS Orders
FROM Sales.SalesOrderHeader h LEFT JOIN Sales.CurrencyRate r ON h.CurrencyRateID=r.CurrencyRateID
GROUP BY r.FromCurrencyCode,r.ToCurrencyCode;
SELECT h.CustomerID,h.SalesOrderID,d.SalesOrderDetailID,h.OrderDate,
 DATEFROMPARTS(YEAR(h.OrderDate),MONTH(h.OrderDate),1) AS m,
 d.ProductID,d.UnitPriceDiscount,d.LineTotal AS revenue,
 d.OrderQty*COALESCE(pc.StandardCost,p.StandardCost) AS cost,
 CASE WHEN pc.ProductID IS NULL THEN 1 ELSE 0 END AS fallback
INTO #lines
FROM Sales.SalesOrderHeader h
JOIN Sales.SalesOrderDetail d ON d.SalesOrderID=h.SalesOrderID
JOIN Production.Product p ON p.ProductID=d.ProductID
LEFT JOIN Production.ProductCostHistory pc ON pc.ProductID=p.ProductID
 AND h.OrderDate>=pc.StartDate AND (pc.EndDate IS NULL OR h.OrderDate<DATEADD(day,1,pc.EndDate));
IF EXISTS(SELECT SalesOrderDetailID FROM #lines GROUP BY SalesOrderDetailID HAVING COUNT(*)<>1)
 OR (SELECT COUNT(*) FROM #lines)<>(SELECT COUNT(*) FROM Sales.SalesOrderDetail)
 THROW 50001,'Check cost history overlaps or missing lines',1;
SELECT COUNT(DISTINCT SalesOrderID) orders,SUM(fallback) fallback_lines,
 SUM(revenue-cost)/NULLIF(SUM(revenue),0) AS margin FROM #lines;
SELECT UnitPriceDiscount,SUM(revenue) sales,SUM(revenue-cost) profit,
 SUM(revenue-cost)/NULLIF(SUM(revenue),0) margin FROM #lines GROUP BY UnitPriceDiscount;
WITH monthly AS (SELECT m,SUM(revenue) sales FROM #lines GROUP BY m),
prior AS (SELECT *,LAG(sales) OVER(ORDER BY m) prev,LAG(m) OVER(ORDER BY m) pm,
 LAG(sales,12) OVER(ORDER BY m) py,LAG(m,12) OVER(ORDER BY m) pym,
 AVG(sales) OVER(PARTITION BY YEAR(m)) annual_mean FROM monthly)
SELECT m,sales,CASE WHEN DATEDIFF(month,pm,m)=1 THEN sales/NULLIF(prev,0)-1 END mom,
 CASE WHEN DATEDIFF(month,pym,m)=12 THEN sales/NULLIF(py,0)-1 END yoy,
 CASE WHEN YEAR(m) IN (2012,2013) THEN 100*sales/NULLIF(annual_mean,0) END seasonal_index
FROM prior ORDER BY m;
WITH customers AS (SELECT CustomerID,SUM(revenue) sales,SUM(revenue-cost) profit FROM #lines GROUP BY CustomerID),
ranked AS (SELECT *,RANK() OVER(ORDER BY profit DESC) profit_rank,
 ROW_NUMBER() OVER(ORDER BY sales DESC,CustomerID) sales_position,
 SUM(sales) OVER(ORDER BY sales DESC,CustomerID ROWS UNBOUNDED PRECEDING) running,
 SUM(sales) OVER() total FROM customers)
SELECT *,profit/NULLIF(sales,0) margin,
 CASE WHEN total<=0 THEN NULL WHEN (running-sales)/NULLIF(total,0)<0.80 THEN 'A'
 WHEN (running-sales)/NULLIF(total,0)<0.95 THEN 'B' ELSE 'C' END revenue_class
FROM ranked ORDER BY sales_position;
DROP TABLE #lines;
SET STATISTICS TIME OFF;
SET STATISTICS IO OFF;
