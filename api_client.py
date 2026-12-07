import requests
import allure
from urls import CREATE_USER, LOGIN_USER, DELETE_USER, CREATE_ORDER

@allure.step("Создание пользователя")
def register_user(payload):
    return requests.post(CREATE_USER, json=payload)

@allure.step("Авторизация пользователя")
def login_user(payload):
    return requests.post(LOGIN_USER, json=payload)

@allure.step("Удаление пользователя")
def delete_user(token):
    return requests.delete(DELETE_USER, headers={"Authorization": token})

@allure.step("Создание заказа")
def create_order(payload, token=None):
    headers = {"Authorization": token} if token else {}
    return requests.post(CREATE_ORDER, json=payload, headers=headers)