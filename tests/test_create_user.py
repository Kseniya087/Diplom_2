import pytest
import allure
from helpers import generate_user_data
from api_client import register_user, login_user
from data import TestData


@allure.epic("Создание пользователя")
@allure.feature("API /api/auth/register")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user(self, cleanup_user):
        email, password, name = generate_user_data()
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        response = register_user(payload)

        assert response.status_code == 200
        assert response.json()["success"] is True

        login_res = login_user({"email": email, "password": password})
        cleanup_user.append(login_res.json().get("accessToken"))


    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user(self, user_data, cleanup_user):
            payload = {
                "email": user_data["email"],
                "password": user_data["password"],
                "name": user_data["name"]
            }
            response = register_user(payload)
    
            assert response.status_code == 403
            response_json = response.json()
            assert response_json.get("success") is False
            assert response.json().get("message") == "User already exists"


    @allure.title("Создание пользователя, без обязательного поля")
    @pytest.mark.parametrize("payload", [
         {"password": TestData.FAKE_PASSWORD, "name": TestData.FAKE_NAME}, 
         {"email": TestData.FAKE_EMAIL, "name": TestData.FAKE_NAME}, 
         {"email": TestData.FAKE_EMAIL, "password": TestData.FAKE_PASSWORD}
         ])
    def test_create_user_missing_field(self, payload):
         response = register_user(payload)

         assert response.status_code == 403
         response_json = response.json()
         assert response_json.get("success") is False
         assert response.json().get("message") == "Email, password and name are required fields"
         