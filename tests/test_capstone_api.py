
import pytest
import requests

from conftest import BASE_URL


HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json",
}


def get_available_product():
    """
    Retrieve a product from the API to use in cart tests.
    """
    response = requests.get(
        f"{BASE_URL}/products",
        headers=HEADERS,
        timeout=10,
    )

    assert response.status_code == 200, (
        f"Could not retrieve products: {response.text}"
    )

    data = response.json()

    # The API may return products inside a data object.
    products = data.get("data", data) if isinstance(data, dict) else data

    assert isinstance(products, list), (
        "Expected the products response to contain a list."
    )

    assert products, "The product catalogue is empty."

    return products[0]


def test_add_product_to_cart(cart):
    """
    Verify that a valid product can be added to a new cart.
    """
    product = get_available_product()

    product_id = product["id"]

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json={
            "product_id": product_id,
            "quantity": 1,
        },
        timeout=10,
    )

    assert response.status_code == 200, response.text

    result = response.json()

    assert result.get("result") == "item added or updated"

    # Retrieve the cart and verify that the item was persisted.
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10,
    )

    assert cart_response.status_code == 200, cart_response.text

    cart_data = cart_response.json()

    assert isinstance(cart_data, dict)

    # Check the returned cart data for the added product.
    cart_items = cart_data.get("cart_items", [])

    assert any(
        str(item.get("product_id")) == str(product_id)
        and int(item.get("quantity", 0)) >= 1
        for item in cart_items
    ), f"Product {product_id} was not found in the retrieved cart."


@pytest.mark.parametrize(
    "payload",
    [
        pytest.param(
            {"product_id": "VALID_PRODUCT", "quantity": 0},
            id="zero-quantity",
        ),
        pytest.param(
            {"product_id": "VALID_PRODUCT", "quantity": -1},
            id="negative-quantity",
        ),
        pytest.param(
            {"product_id": "VALID_PRODUCT"},
            id="missing-quantity",
        ),
    ],
)
def test_invalid_cart_quantity_is_rejected(cart, payload):
    """
    Verify that invalid quantities are rejected.

    Each test receives its own cart through the fixture.
    """
    product = get_available_product()

    test_payload = payload.copy()
    test_payload["product_id"] = product["id"]

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json=test_payload,
        timeout=10,
    )

    assert response.status_code == 422, (
        f"Expected 422 for {payload}, "
        f"but received {response.status_code}: {response.text}"
    )


def test_adding_item_to_nonexistent_cart_returns_404():
    """
    Verify that the API rejects an attempt to add an item
    to a cart that does not exist.
    """
    product = get_available_product()

    response = requests.post(
        f"{BASE_URL}/carts/non-existent-cart-id",
        headers=HEADERS,
        json={
            "product_id": product["id"],
            "quantity": 1,
        },
        timeout=10,
    )

    assert response.status_code == 404, response.text
