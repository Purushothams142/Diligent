import sqlite3
from pathlib import Path

DETAILED_ORDER_SUMMARY = """
SELECT
    o.order_id,
    o.order_date,
    c.first_name || ' ' || c.last_name AS customer_name,
    c.email,
    pr.name AS product_name,
    pr.category,
    oi.quantity,
    oi.unit_price,
    oi.quantity * oi.unit_price AS line_total,
    o.total_amount,
    p.payment_method,
    p.payment_status
FROM orders o
JOIN customers c   ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products pr    ON oi.product_id = pr.product_id
LEFT JOIN payments p ON o.order_id = p.order_id
ORDER BY o.order_id, oi.order_item_id;
"""

REVENUE_PER_ORDER = """
SELECT
    o.order_id,
    o.order_date,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_id, o.order_date
ORDER BY o.order_id;
"""

CUSTOMER_LIFETIME_VALUE = """
SELECT
    c.customer_id,
    c.first_name || ' ' || c.last_name AS customer_name,
    SUM(oi.quantity * oi.unit_price) AS lifetime_value,
    COUNT(DISTINCT o.order_id) AS orders_count
FROM customers c
JOIN orders o       ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id, customer_name
ORDER BY lifetime_value DESC;
"""

ORDER_PAYMENT_STATUS = """
SELECT
    o.order_id,
    o.order_status,
    p.payment_method,
    p.payment_status,
    p.amount
FROM orders o
LEFT JOIN payments p ON o.order_id = p.order_id
ORDER BY o.order_id;
"""


def run_query(connection: sqlite3.Connection, label: str, query: str) -> None:
    print(f"--- {label} ---")
    cursor = connection.execute(query)
    columns = [description[0] for description in cursor.description]
    rows = cursor.fetchall()
    print("| ".join(columns))
    for row in rows:
        print("| ".join(str(value) for value in row))
    print()


def main() -> None:
    db_path = Path(__file__).parent / "ecom.db"
    if not db_path.exists():
        raise FileNotFoundError("Database ecom.db not found. Run ingest.py first.")

    with sqlite3.connect(db_path) as conn:
        run_query(conn, "Detailed Order Summary", DETAILED_ORDER_SUMMARY)
        run_query(conn, "Revenue Per Order", REVENUE_PER_ORDER)
        run_query(conn, "Customer Lifetime Value", CUSTOMER_LIFETIME_VALUE)
        run_query(conn, "Order and Payment Status", ORDER_PAYMENT_STATUS)


if __name__ == "__main__":
    main()

