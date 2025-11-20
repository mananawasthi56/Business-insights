
-- Sample SQL queries
SELECT region, SUM(sales) as total_sales FROM sales GROUP BY region ORDER BY total_sales DESC;
