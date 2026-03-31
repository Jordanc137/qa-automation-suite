from api.fake_store import get_cart

class TestCartEndpoints:

    def test_get_cart_status_200(self):
        response = get_cart(1)
        assert response.status_code == 200

    def test_cart_has_products(self):
        cart = get_cart(1).json()
        assert "products" in cart
        assert len(cart["products"]) > 0

    def test_cart_product_quantity_positive(self):
        cart = get_cart(1).json()
        for item in cart["products"]:
            assert item["quantity"] > 0