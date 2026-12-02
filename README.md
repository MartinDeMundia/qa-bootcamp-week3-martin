## Running the Tests

### Setup

Activate the virtual environment:

```bash
source venv/bin/activate
```

Install dependencies if needed:

```bash
pip install -r requirements.txt
```

### Run all tests

```bash
python -m pytest -v
```

Run a specific test file:

```bash
python -m pytest tests/test_api.py -v
```

### Test Coverage

| Test file | What it covers |
|---|---|
| `tests/test_pytest_basics.py` | Basic assertions and parameterized tests |
| `tests/test_get_weather.py` | Weather function behaviour, including temperature boundaries |
| `tests/test_is_prime.py` | Prime number checks using different inputs |
| `tests/test_profile_validator.py` | Profile validation and handling of missing notification settings |
| `tests/test_api.py` | Products API status, total count, and product fields |
| `tests/test_cart.py` | Cart creation, adding products, and missing quantity validation |
| `tests/test_shop_data.py` | SQL data-quality checks for customer references and duplicate emails |

### Notes on Expected Failures

- `test_missing_quantity_is_rejected` expects HTTP 422, but the API currently returns HTTP 404 when quantity is missing.
- `test_every_order_has_a_customer` identifies three orders referencing customer IDs that do not exist.
- `test_customer_emails_are_unique` identifies four customer records with duplicate email addresses.

