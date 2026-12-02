import pytest
from python_basics.pytest_basics import is_prime
@pytest.mark.parametrize(
    "number, expected",
    [
        (2, True),
        (3, True),
        (4, False),
        (5, True),
        (6, False),
        (7, True),
        (8, False),
        (9, False),
        (10, False),
    ]
)
def test_is_prime(number, expected):
    assert is_prime(number) == expected