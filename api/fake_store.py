import requests

BASE_URL = "https://fakestoreapi.com"

def get_all_products():
    return requests.get(f"{BASE_URL}/products")

def get_product(product_id):
    return requests.get(f"{BASE_URL}/products/{product_id}")

def get_all_users():
    return requests.get(f"{BASE_URL}/users")

def get_cart(cart_id):
    return requests.get(f"{BASE_URL}/carts/{cart_id}")

def create_product(payload):
    return requests.post(f"{BASE_URL}/products", json=payload)