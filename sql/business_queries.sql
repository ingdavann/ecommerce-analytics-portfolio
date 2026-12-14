-- 1. Monthly revenue and order count (completed orders only)
SELECT DATE_TRUNC('month', order_date) AS month,
       SUM(quantity * unit_price * (1 - discount_pct)) AS revenue,
       COUNT(DISTINCT order_id) AS orders
FROM orders
WHERE order_status = 'Completed'
GROUP BY 1 ORDER BY 1;

-- 2. Revenue by product category
SELECT p.category,
       SUM(o.quantity * o.unit_price * (1 - o.discount_pct)) AS revenue
FROM orders o JOIN products p USING (product_id)
WHERE o.order_status = 'Completed'
GROUP BY p.category ORDER BY revenue DESC;

-- 3. Revenue by customer segment
SELECT c.segment,
       SUM(o.quantity * o.unit_price * (1 - o.discount_pct)) AS revenue,
       COUNT(DISTINCT o.customer_id) AS customers
FROM orders o JOIN customers c USING (customer_id)
WHERE o.order_status = 'Completed'
GROUP BY c.segment ORDER BY revenue DESC;

-- 4. Return rate (excluding cancelled orders from denominator)
SELECT
  100.0 * COUNT(*) FILTER (WHERE order_status='Returned')
  / NULLIF(COUNT(*) FILTER (WHERE order_status <> 'Cancelled'),0) AS return_rate_pct
FROM orders;

-- 5. Top 10 products by revenue
SELECT p.product_name,
       SUM(o.quantity * o.unit_price * (1 - o.discount_pct)) AS revenue
FROM orders o JOIN products p USING (product_id)
WHERE o.order_status = 'Completed'
GROUP BY p.product_name ORDER BY revenue DESC LIMIT 10;
