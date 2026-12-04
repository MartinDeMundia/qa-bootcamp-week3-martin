
import pytest


def get_columns(db, table_name):
    """
    Return the column names for a SQLite table.
    """
    cursor = db.execute(f"PRAGMA table_info({table_name})")
    return {row[1] for row in cursor.fetchall()}


@pytest.mark.xfail(
    strict=True,
    reason="Previously identified orphan orders require investigation."
)
def test_orders_reference_existing_customers(db):
    """
    Check referential integrity between orders and customers.
    """
    orders_columns = get_columns(db, "orders")
    customers_columns = get_columns(db, "customers")

    assert "customer_id" in orders_columns
    assert "id" in customers_columns

    cursor = db.execute("""
        SELECT orders.id, orders.customer_id
        FROM orders
        LEFT JOIN customers
            ON orders.customer_id = customers.id
        WHERE customers.id IS NULL
    """)

    orphan_orders = cursor.fetchall()

    assert orphan_orders == [], (
        f"Orders reference customers that do not exist: {orphan_orders}"
    )

@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: duplicate email query identified "
        "4 customer records sharing two email addresses."
    )
)
def test_customer_emails_are_unique(db):
    """
    Check that customer email addresses are not duplicated.
    """
    customer_columns = get_columns(db, "customers")

    assert "email" in customer_columns

    cursor = db.execute("""
        SELECT email, COUNT(*) AS occurrences
        FROM customers
        WHERE email IS NOT NULL
        GROUP BY email
        HAVING COUNT(*) > 1
    """)

    duplicate_emails = cursor.fetchall()

    assert duplicate_emails == [], (
        f"Duplicate customer email addresses found: {duplicate_emails}"
    )


@pytest.mark.xfail(
    strict=True,
    reason=(
        "Investigation required: order 57 previously showed a "
        "KES 10.00 difference between its stored total and item total. "
        "Confirm discounts and other adjustments before classifying it."
    ),
)
def test_order_totals_match_order_items(db):
    """
    Compare stored order totals against the sum of order item totals.

    This assumes order_items contains order_id, quantity and price,
    and orders contains id and total. Confirm these names against
    the actual SQLite schema before running.
    """
    orders_columns = get_columns(db, "orders")
    items_columns = get_columns(db, "order_items")

    required_order_columns = {"id", "total"}
    required_item_columns = {"order_id", "quantity", "price"}

    assert required_order_columns.issubset(orders_columns), (
        f"Unexpected orders schema: {orders_columns}"
    )

    assert required_item_columns.issubset(items_columns), (
        f"Unexpected order_items schema: {items_columns}"
    )

    cursor = db.execute("""
        SELECT
            orders.id,
            orders.total,
            COALESCE(
                SUM(order_items.quantity * order_items.price),
                0
            ) AS calculated_total
        FROM orders
        LEFT JOIN order_items
            ON orders.id = order_items.order_id
        GROUP BY orders.id, orders.total
        HAVING ABS(
            orders.total - calculated_total
        ) > 0.01
    """)

    discrepancies = cursor.fetchall()

    assert discrepancies == [], (
        f"Order total discrepancies found: {discrepancies}"
    )
