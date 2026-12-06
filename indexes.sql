
EXPLAIN ANALYZE
SELECT * FROM orders WHERE customer_id = 500;
CREATE INDEX idx_orders_customer_id ON orders (customer_id);

EXPLAIN ANALYZE
SELECT * FROM orders WHERE customer_id = 500;

EXPLAIN ANALYZE
SELECT * FROM order_items WHERE product_id = 50;

CREATE INDEX idx_order_items_product_id ON order_items (product_id);

EXPLAIN ANALYZE
SELECT * FROM order_items WHERE product_id = 50;
