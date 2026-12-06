"""Звіт по базі даних інтернет-магазину shop-db."""

import psycopg

DB_PARAMS = {
    "dbname": "shop",
    "user": "postgres",
    "password": "postgres",
    "host": "localhost",
    "port": 5432,
}

TOP_CUSTOMERS_LIMIT = 5
LOW_STOCK_THRESHOLD = 10


def print_header(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def report_top_customers(cur, limit: int) -> None:
    print_header(f"Топ-{limit} клієнтів за сумою оплачених замовлень")
    cur.execute(
        """
        SELECT c.name, sum(oi.quantity * oi.price) AS total_spent
        FROM customers c
        JOIN orders o ON o.customer_id = c.id
        JOIN order_items oi ON oi.order_id = o.id
        WHERE o.status = 'paid'
        GROUP BY c.id, c.name
        ORDER BY total_spent DESC
        LIMIT %s;
        """,
        (limit,),
    )
    for name, total in cur.fetchall():
        print(f"  {name:<20} {total:>12.2f} грн")


def report_revenue_by_category(cur) -> None:
    print_header("Виручка по категоріях (оплачені замовлення)")
    cur.execute(
        """
        SELECT p.category, sum(oi.quantity * oi.price) AS revenue
        FROM products p
        JOIN order_items oi ON oi.product_id = p.id
        JOIN orders o ON o.id = oi.order_id
        WHERE o.status = 'paid'
        GROUP BY p.category
        ORDER BY revenue DESC;
        """
    )
    for category, revenue in cur.fetchall():
        print(f"  {category:<15} {revenue:>14.2f} грн")


def report_customers_without_orders(cur) -> None:
    print_header("Клієнти без жодного замовлення")
    cur.execute(
        """
        SELECT count(*)
        FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.id
        WHERE o.id IS NULL;
        """
    )
    (count,) = cur.fetchone()
    print(f"  Кількість: {count}")


def report_products_without_sales(cur) -> None:
    print_header("Товари, які ще не продавались")
    cur.execute(
        """
        SELECT p.id, p.name
        FROM products p
        LEFT JOIN order_items oi ON oi.product_id = p.id
        WHERE oi.order_id IS NULL
        ORDER BY p.id;
        """
    )
    rows = cur.fetchall()
    if not rows:
        print("  Немає — усі товари хоч раз продавались")
    for product_id, name in rows:
        print(f"  #{product_id:<5} {name}")


def report_cancelled_percent(cur) -> None:
    print_header("Частка скасованих замовлень")
    cur.execute(
        """
        SELECT round(
            100.0 * count(*) FILTER (WHERE status = 'cancelled') / count(*),
            2
        )
        FROM orders;
        """
    )
    (percent,) = cur.fetchone()
    print(f"  {percent}%")


def report_average_order_value(cur) -> None:
    print_header("Середній чек по оплачених замовленнях")
    cur.execute(
        """
        SELECT round(avg(order_total), 2)
        FROM (
            SELECT o.id, sum(oi.quantity * oi.price) AS order_total
            FROM orders o
            JOIN order_items oi ON oi.order_id = o.id
            WHERE o.status = 'paid'
            GROUP BY o.id
        ) AS per_order;
        """
    )
    (avg_value,) = cur.fetchone()
    print(f"  {avg_value:.2f} грн")


def report_low_stock(cur, threshold: int) -> None:
    print_header(f"Товари з низьким залишком (stock < {threshold})")
    cur.execute(
        """
        SELECT id, name, stock
        FROM products
        WHERE stock < %s
        ORDER BY stock ASC;
        """,
        (threshold,),
    )
    rows = cur.fetchall()
    if not rows:
        print("  Немає товарів з низьким залишком")
    for product_id, name, stock in rows:
        print(f"  #{product_id:<5} {name:<15} залишок: {stock}")


def main() -> None:
    with psycopg.connect(**DB_PARAMS) as conn:
        with conn.cursor() as cur:
            print("ЗВІТ ПО ІНТЕРНЕТ-МАГАЗИНУ")
            print("=" * 40)

            report_top_customers(cur, TOP_CUSTOMERS_LIMIT)
            report_revenue_by_category(cur)
            report_customers_without_orders(cur)
            report_products_without_sales(cur)
            report_average_order_value(cur)
            report_cancelled_percent(cur)
            report_low_stock(cur, LOW_STOCK_THRESHOLD)

            print()
            print("=" * 40)


if __name__ == "__main__":
    main()