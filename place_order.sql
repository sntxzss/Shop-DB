BEGIN;

UPDATE products
SET stock = stock - 3
WHERE id = 15 AND stock >= 3;

INSERT INTO orders (customer_id, status)
VALUES (1, 'new')
RETURNING id \gset order_

INSERT INTO order_items (order_id, product_id, quantity, price)
VALUES (:order_id, 15, 3, (SELECT price FROM products WHERE id = 15));
COMMIT;
BEGIN;

UPDATE products
SET stock = stock - 9999
WHERE id = 20 AND stock >= 9999;

ROLLBACK;