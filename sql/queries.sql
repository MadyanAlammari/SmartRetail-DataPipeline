-- ==========================================================
-- Smart Retail Data Pipeline
-- SQL Analysis Queries
-- Author: Madyan Alammari
-- ==========================================================


/*
==============================================================
KPI 01 - Total Customers
Description:
Returns the total number of customers.
==============================================================
*/

SELECT COUNT(*) AS total_customers
FROM customers;



/*
==============================================================
KPI 02 - Total Orders
Description:
Returns the total number of orders.
==============================================================
*/

SELECT COUNT(*) AS total_orders
FROM orders;



/*
==============================================================
KPI 03 - Total Products
Description:
Returns the total number of products.
==============================================================
*/

SELECT COUNT(*) AS total_products
FROM products;



/*
==============================================================
KPI 04 - Total Returns
Description:
Returns the total number of returned orders.
==============================================================
*/

SELECT COUNT(*) AS total_returns
FROM returns;



/*
==============================================================
Sales 01 - Top Selling Products
Description:
Returns the top 10 products by quantity sold.
==============================================================
*/

SELECT
    p.product_name,
    SUM(o.quantity) AS total_quantity_sold
FROM orders o
JOIN products p
    ON o.product_id = p.product_id
GROUP BY p.product_name
ORDER BY total_quantity_sold DESC
LIMIT 10;