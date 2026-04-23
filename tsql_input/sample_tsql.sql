WITH Sales_CTE AS (
    SELECT 
        OrderID,
        CustomerID,
        SalesAmount,
        OrderDate,
        ROW_NUMBER() OVER (PARTITION BY CustomerID ORDER BY OrderDate DESC) as Rank
    FROM Sales
)
SELECT TOP 10
    OrderID,
    CustomerID,
    ISNULL(SalesAmount, 0) as Amount,
    IIF(SalesAmount > 1000, 'High', 'Low') as Category,
    OrderDate,
    GETDATE() as ProcessedAt,
    'Cust: ' + CAST(CustomerID AS VARCHAR) as Description
FROM Sales_CTE
WHERE Rank = 1;
