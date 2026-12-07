import pytest
import allure
from data import TestData
from api_client import login_user

@allure.epic("Логин пользователя")
@allure.feature("API /api/auth/login")
class TestLoginUser:

    @allure.title("Успешный вход под существующим пользователем")
    def test_login_user_success(self, user_data):
        login_payload = {
            "email": user_data["email"],
            "password": user_data["password"]}
        response = login_user(login_payload)
        assert response.status_code == 200
        response_json = response.json()
        assert response.json().get("success") is True
        assert "accessToken" in response_json

    @allure.title("Вход с неверным логином или паролем")
    @pytest.mark.parametrize("payload", [
        {"email": TestData.CORRECT_EMAIL, "password": TestData.WRONG_PASS}, 
        {"email": TestData.WRONG_EMAIL, "password": TestData.CORRECT_PASS}
    ])
    def test_login_wrong_credentials(self, payload):
        response = login_user(payload)
        assert response.status_code == 401
        response_json = response.json()
        assert response_json.get("success") is False
        assert response.json().get("message") == "email or password are incorrect"
