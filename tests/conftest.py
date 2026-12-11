import pytest
import requests
from helpers import generate_user_data
from api_client import register_user, login_user, delete_user
from urls import DELETE_USER

@pytest.fixture
def user_data():
    email, password, name = generate_user_data()
    payload = {"email": email, "password": password, "name": name}
    
    register_user(payload)
    
    login_response = login_user({"email": email, "password": password})
    token = login_response.json().get("accessToken")
    
    yield {"email": email, "password": password, "name": name, "token": token}
    
    if token:
        delete_user(token)

@pytest.fixture
def cleanup_user():
    tokens = []

    yield tokens

    for token in tokens:
        if token:
            requests.delete(DELETE_USER, headers={"Authorization": token})