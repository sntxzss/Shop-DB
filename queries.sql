SELECT
    c.id,
    c.name,
    sum(oi.quantity * oi.price) AS total_spent
FROM customers c
JOIN orders o ON o.customer_id = c.id
JOIN order_items oi ON oi.order_id = o.id
WHERE o.status = 'paid'
GROUP BY c.id, c.name
ORDER BY total_spent DESC
LIMIT 5;

SELECT
    p.category,
    sum(oi.quantity * oi.price) AS revenue
FROM products p
JOIN order_items oi ON oi.product_id = p.id
JOIN orders o ON o.id = oi.order_id
WHERE o.status = 'paid'
GROUP BY p.category
ORDER BY revenue DESC;

SELECT c.id, c.name, c.email
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL
ORDER BY c.id;

SELECT p.id, p.name, p.category, p.stock
FROM products p
LEFT JOIN order_items oi ON oi.product_id = p.id
WHERE oi.order_id IS NULL
ORDER BY p.id;

SELECT round(avg(order_total), 2) AS avg_order_value
FROM (
    SELECT o.id, sum(oi.quantity * oi.price) AS order_total
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.id
    WHERE o.status = 'paid'
    GROUP BY o.id
) AS per_order;

SELECT
    date_trunc('month', o.created_at)::date AS month,
    sum(oi.quantity * oi.price) AS revenue
FROM orders o
JOIN order_items oi ON oi.order_id = o.id
WHERE o.status = 'paid'
GROUP BY month
ORDER BY month;

SELECT
    p.id,
    p.name,
    sum(oi.quantity) AS units_sold
FROM products p
JOIN order_items oi ON oi.product_id = p.id
JOIN orders o ON o.id = oi.order_id
WHERE o.status = 'paid'
GROUP BY p.id, p.name
ORDER BY units_sold DESC
LIMIT 10;

SELECT
    round(
        100.0 * count(*) FILTER (WHERE status = 'cancelled') / count(*),
        2
    ) AS cancelled_percent
FROM orders;

SELECT
    c.city,
    count(DISTINCT c.id) AS paying_customers
FROM customers c
JOIN orders o ON o.customer_id = c.id AND o.status = 'paid'
GROUP BY c.city
ORDER BY paying_customers DESC
LIMIT 5;

SELECT
    p.id,
    p.name,
    p.stock,
    sum(oi.quantity) AS units_sold
FROM products p
JOIN order_items oi ON oi.product_id = p.id
JOIN orders o ON o.id = oi.order_id AND o.status = 'paid'
WHERE p.stock < 10
GROUP BY p.id, p.name, p.stock
HAVING sum(oi.quantity) > 20
ORDER BY units_sold DESC;