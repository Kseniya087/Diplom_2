import allure
from api_client import create_order
from data import TestData

@allure.epic("Создание заказа")
@allure.feature("API /api/orders")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и с ингредиентами")
    def test_create_order_with_auth(self, user_data):
        token = user_data["token"]
        payload = {"ingredients": [TestData.INGREDIENT_1, TestData.INGREDIENT_2]}
        response = create_order(payload=payload, token=token)

        assert response.status_code == 200
        assert response.json().get("success") is True


    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_auth(self):
        payload = {"ingredients": [TestData.INGREDIENT_3]}
        response = create_order(payload=payload)

        assert response.status_code == 200
        assert response.json().get("success") is True


    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients(self, user_data):
        token = user_data["token"]
        payload = {"ingredients": [TestData.INGREDIENT_1]}
        response = create_order(payload=payload, token=token)
        response_json = response.json()
        
        assert response.status_code == 200
        assert response.json().get("success") is True
        assert "number" in response_json["order"]
        assert response_json["order"]["number"] > 0
        assert "name" in response_json


    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients(self, user_data):
        token = user_data["token"]
        payload = {"ingredients": []}
        response = create_order(payload=payload, token=token)
            
        assert response.status_code == 400
        assert response.json().get("message") ==  "Ingredient ids must be provided"


    @allure.title("Создание заказа с неверным хешем ингридиентов")
    def test_create_order_invalid_hash(self, user_data):
        token = user_data["token"]
        payload = {"ingredients": [TestData.INVALID_HASH]}
        response = create_order(payload=payload, token=token)
                    
        assert response.status_code == 500