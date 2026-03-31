import pytest
import time
from api.fake_store import get_all_products, get_product, create_product

class TestProductEndpoints:

    def test_get_all_products_status_200(self):
        response = get_all_products()
        assert response.status_code == 200

    def test_get_all_products_returns_list(self):
        response = get_all_products()
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_product_has_required_fields(self):
        response = get_all_products()
        products = response.json()
        required_fields = ["id", "title", "price", "category", "image"]
        for product in products:
            for field in required_fields:
                assert field in product

    def test_get_single_product_valid_id(self):
        response = get_product(1)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1

    def test_product_price_is_positive(self):
        response = get_all_products()
        products = response.json()
        for product in products:
            assert product["price"] > 0

    def test_create_product_returns_200(self):
        payload = {
            "title": "Producto de Prueba QA",
            "price": 99.99,
            "description": "Creado por suite de pruebas automatizadas",
            "image": "https://fakestoreapi.com/img/test.jpg",
            "category": "electronics"
        }
        response = create_product(payload)
        assert response.status_code in [200, 201]

    def test_response_time_under_3_seconds(self):
        start = time.time()
        get_all_products()
        elapsed = time.time() - start
        assert elapsed < 3