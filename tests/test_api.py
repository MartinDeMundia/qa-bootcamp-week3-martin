import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def get_products():
    return requests.get(f"{BASE_URL}/products", timeout=10)


def test_products_endpoint_returns_valid_total():
    response = get_products()

    assert response.status_code == 200

    data = response.json()
    total = data.get("total")

    assert isinstance(total, (int, float)) and not isinstance(total, bool)
    assert total > 0


def test_first_product_has_name_and_price():
    response = get_products()

    assert response.status_code == 200

    data = response.json()
    products = data.get("data", [])

    assert len(products) > 0

    first_product = products[0]

    assert isinstance(first_product.get("name"), str)
    assert first_product["name"].strip() != ""

    assert isinstance(first_product.get("price"), (int, float))