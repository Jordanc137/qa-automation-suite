from api.fake_store import get_all_users

class TestUserEndpoints:

    def test_get_all_users_status_200(self):
        response = get_all_users()
        assert response.status_code == 200

    def test_users_have_email_field(self):
        users = get_all_users().json()
        for user in users:
            assert "email" in user
            assert "@" in user["email"]

    def test_users_have_address(self):
        users = get_all_users().json()
        for user in users:
            assert "address" in user
            assert "city" in user["address"]
            assert "zipcode" in user["address"]