
## Day 15 – API and Database Capstone Mugambi M. Mundia

### Scope

This capstone covers two areas:

1. Toolshop REST API
2. Shop SQLite database

### API tests

File: `tests/test_capstone_api.py`

The API tests cover:

- Adding a valid product to a cart.
- Verifying that the added product is persisted.
- Validating zero, negative and missing quantities.
- Attempting to add a product to a non-existent cart.

The existing `cart` fixture creates and deletes a cart for each test.

### Database tests

File: `tests/test_capstone_db.py`

The database tests cover:

- Referential integrity between orders and customers.
- Duplicate customer email addresses.
- Reconciliation of order totals against order items.

The existing `db` fixture opens the SQLite database in read-only mode.

Known data discrepancies are documented as expected failures pending investigation.

### Running the tests

Run API tests:

```bash
pytest tests/test_capstone_api.py -v
```

Run database tests:

```bash
pytest tests/test_capstone_db.py -v
```

Run the complete test suite:

```bash
pytest -v
```

Run with expected failures included in the summary:

```bash
pytest -v -ra
```
