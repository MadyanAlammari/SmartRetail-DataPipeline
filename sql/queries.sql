-- Synthetic retail analysis. Revenue uses generated product prices; returns assume full orders.
SELECT COUNT(*) AS total_customers FROM customers;
SELECT COUNT(*) AS total_orders FROM orders;
SELECT COUNT(*) AS total_products FROM products;
SELECT COUNT(*) AS total_returns FROM returns;
SELECT SUM(gross_revenue) AS gross_revenue FROM order_sales;
SELECT product_name, SUM(quantity) AS quantity_sold FROM order_sales GROUP BY product_id, product_name ORDER BY quantity_sold DESC LIMIT 10;
SELECT category, SUM(gross_revenue) AS gross_revenue FROM order_sales GROUP BY category ORDER BY gross_revenue DESC;
SELECT * FROM monthly_sales ORDER BY month;
SELECT customer_id, SUM(gross_revenue) AS gross_revenue FROM order_sales GROUP BY customer_id ORDER BY gross_revenue DESC LIMIT 10;
SELECT city, COUNT(*) AS orders FROM order_sales GROUP BY city ORDER BY orders DESC;
SELECT reason, COUNT(*) AS returned_orders FROM returns GROUP BY reason ORDER BY returned_orders DESC;
