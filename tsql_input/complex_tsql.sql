-- Complex T-SQL with CROSS APPLY, Date Logic, and MERGE
WITH MonthlySales AS (
    SELECT 
        CustomerID,
        SUM(SalesAmount) as TotalSales,
        DATEADD(month, DATEDIFF(month, 0, OrderDate), 0) as MonthStart
    FROM Sales
    WHERE OrderDate >= DATEADD(year, -1, GETDATE())
    GROUP BY CustomerID, DATEADD(month, DATEDIFF(month, 0, OrderDate), 0)
)
SELECT TOP 5
    m.CustomerID,
    m.TotalSales,
    c.CustomerName,
    ca.LastOrderDate,
    DATEDIFF(day, ca.LastOrderDate, GETDATE()) as DaysSinceLastOrder,
    TRY_CAST(m.TotalSales AS DECIMAL(18,2)) as ValidatedSales
FROM MonthlySales m
JOIN Customers c ON m.CustomerID = c.CustomerID
CROSS APPLY (
    SELECT MAX(OrderDate) as LastOrderDate
    FROM Sales s
    WHERE s.CustomerID = m.CustomerID
) ca
ORDER BY m.TotalSales DESC;

-- MERGE Statement (Often tricky for transpilers)
MERGE TargetTable AS T
USING SourceTable AS S
ON T.ID = S.ID
WHEN MATCHED THEN
    UPDATE SET T.Val = S.Val, T.UpdateTime = GETDATE()
WHEN NOT MATCHED THEN
    INSERT (ID, Val, UpdateTime) VALUES (S.ID, S.Val, GETDATE());
