import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def get_product_id():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    products = response.json()["data"]

    assert len(products) > 0

    return products[0]["id"]


def test_add_product_to_cart(cart):
    product_id = get_product_id()

    print(f"Cart ID: {cart}")

    # Add product to cart
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 2
        },
        timeout=10
    )

    assert response.status_code == 200

    # Retrieve cart and verify product
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()

    assert any(
        item["product_id"] == product_id
        and item["quantity"] == 2
        for item in cart_data["cart_items"]
    )


# def test_missing_quantity_is_rejected(cart):
#     product_id = get_product_id()

#     response = requests.post(
#         f"{BASE_URL}/carts/{cart}",
#         json={
#             "product_id": product_id
#         },
#         timeout=10
#     )

#     assert response.status_code == 422
#     assert "quantity" in response.text.lower()

def test_missing_quantity_is_rejected(cart):
    product_id = get_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id
        },
        headers={
            "Accept": "application/json"
        },
        timeout=10
    )

    assert response.status_code == 422
    assert "quantity" in response.text.lower()