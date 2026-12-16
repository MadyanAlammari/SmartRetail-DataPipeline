CREATE VIEW order_sales AS
SELECT o.order_id, o.customer_id, c.city, o.product_id, p.product_name, p.category,
       o.order_date, o.quantity, p.price AS unit_price, o.quantity * p.price AS gross_revenue,
       CASE WHEN EXISTS (SELECT 1 FROM returns r WHERE r.order_id = o.order_id) THEN 1 ELSE 0 END AS is_returned
FROM orders o JOIN products p ON p.product_id = o.product_id
JOIN customers c ON c.customer_id = o.customer_id;

CREATE VIEW monthly_sales AS
SELECT substr(order_date, 1, 7) AS month, COUNT(*) AS orders,
       SUM(gross_revenue) AS gross_revenue,
       SUM(CASE WHEN is_returned = 1 THEN gross_revenue ELSE 0 END) AS returned_revenue,
       SUM(CASE WHEN is_returned = 0 THEN gross_revenue ELSE 0 END) AS net_revenue
FROM order_sales GROUP BY substr(order_date, 1, 7);
