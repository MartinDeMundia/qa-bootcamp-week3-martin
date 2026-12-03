
import pytest


# 1. Basic test and assertion
def add_numbers(a, b):
    return a + b


def test_add_numbers():
    result = add_numbers(2, 3)
    assert result == 5


# 2. More assertions
def test_string_operations():
    name = "Martin"

    assert name == "Martin"
    assert name != "Jones"
    assert len(name) == 6
    assert "art" in name


def test_boolean_assertions():
    is_available = True

    assert is_available
    assert not False


# 3. Parameterized testing
@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (10, 5, 15),
        (0, 0, 0),
        (-2, 2, 0),
        (7, 8, 15),
    ]
)
def test_add_numbers_with_different_inputs(a, b, expected):
    assert add_numbers(a, b) == expected
