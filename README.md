## Running Tests and Experiments Mugambi M. Mundia

Activate the virtual environment before running the tests:

```bash
source venv/bin/activate
```

### 1. Run the full regression test suite

Run all tests inside the `tests/` directory:

```bash
pytest
```

Run with verbose output:

```bash
pytest -v
```

### 2. Run individual Pytest test files

**Pytest basics**
```bash
python3 -m pytest -v tests/test_pytest_basics.py
```

**Weather function**
```bash
python3 -m pytest -v tests/test_get_weather.py
```

**Prime number function**
```bash
python3 -m pytest -v tests/test_is_prime.py
```

**Profile validator**
```bash
pytest -v tests/test_profile_validator.py
```

### 3. API testing

Run the API tests:

```bash
pytest -v tests/test_api.py
```

Or:

```bash
python3 -m pytest tests/test_api.py -v
```

### 4. Cart testing

Run the cart tests:

```bash
python -m pytest tests/test_cart.py -v
```

### 5. Database and data quality testing

Run the shop data tests:

```bash
python -m pytest tests/test_shop_data.py -v
```

### 6. Day 14 – Agent regression tests

Run the support agent tests:

```bash
pytest tests/test_agent.py -v
```

These tests check:
- Correct tool selection.
- Correct tool arguments.
- Expected order status changes.
- Maximum number of tool calls.

### 7. Day 14 – Chatbot policy experiments

Run all experiments:

```bash
pytest experiments/
```

Run the chatbot rules experiment independently:

```bash
pytest experiments/test_chatbot_rules.py -v
```

These experiments evaluate chatbot responses against the Toolshop returns policy, including missing conditions, incorrect information and unsupported promises.

### 8. Running the Requests practice script

Run the Requests exercise:

```bash
python3 src/requests_practice.py
```

### 9. Useful Pytest commands

Run a specific test function:

```bash
pytest tests/test_agent.py -v -k "uses_correct_tools"
```

Stop after the first failure:

```bash
pytest -x
```

Show detailed output:

```bash
pytest -vv
```

Run tests and display print statements:

```bash
pytest -s
```

### Notes

- `tests/` contains the regression tests.
- `experiments/` contains the Day 14 chatbot evaluation experiments.
- Some agent tests currently expose intentional failures caused by incorrect tool selection, arguments and order updates. Keep these visible until the agent behaviour is corrected.
- Use `pytest` for the regression suite and `pytest experiments/` for the experiments.