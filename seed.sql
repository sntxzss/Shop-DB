INSERT INTO customers (name, email, city)
SELECT
    'Клієнт ' || n,
    'c' || n || '@shop.ua',
    'city' || (n % 20)
FROM generate_series(1, 1000) AS n;

INSERT INTO products (name, category, price, stock)
SELECT
    'Товар ' || n,
    'category' || (n % 10),
    round((random() * 990 + 10)::numeric, 2),
    (random() * 100)::integer
FROM generate_series(1, 200) AS n;

INSERT INTO orders (customer_id, status, created_at)
SELECT
    n % 900 + 1,
    'paid',
    now() - (n % 365) * interval '1 day'
FROM generate_series(1, 12000) AS n;

INSERT INTO orders (customer_id, status, created_at)
SELECT
    n % 900 + 1,
    'new',
    now() - (n % 365) * interval '1 day'
FROM generate_series(12001, 17000) AS n;

INSERT INTO orders (customer_id, status, created_at)
SELECT
    n % 900 + 1,
    'cancelled',
    now() - (n % 365) * interval '1 day'
FROM generate_series(17001, 20000) AS n;

INSERT INTO order_items (order_id, product_id, quantity, price)
SELECT
    n % 20000 + 1,
    n % 199 + 1,
    (random() * 4 + 1)::integer,
    (SELECT price FROM products WHERE id = n % 199 + 1)
FROM generate_series(1, 50000) AS n
ON CONFLICT (order_id, product_id) DO NOTHING;

ANALYZE customers;
ANALYZE products;
ANALYZE orders;
ANALYZE order_items;