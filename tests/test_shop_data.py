import pytest

@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: LEFT JOIN identified 3 orders "
        "(1, 24 and 48) whose customer_id has no matching customer record."
    )
)
def test_every_order_has_a_customer(db):
    query = """
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL;
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} orders without an existing customer"
    )

@pytest.mark.xfail(
    strict=True,
    reason=(
        "Known database defect: duplicate email query identified "
        "4 customer records sharing two email addresses."
    )
)
def test_customer_emails_are_unique(db):
    query = """
        SELECT c.*
        FROM customers c
        WHERE c.email IN (
            SELECT email
            FROM customers
            GROUP BY email
            HAVING COUNT(*) > 1
        );
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} customer records with duplicate emails"
    )