import pytest
import requests
from selenium import webdriver
from helpers.user_generator import generate_payload
from urls import REGISTER_USER_URL, LOGIN_USER_URL,DELETE_USER_URL


@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    elif request.param == "firefox":
        driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture()
def user_registration():
    """
    Фикстура создаёт уникального пользователя через API и удаляет его после теста.
    Возвращает payload пользователя и токен для авторизации.
    """
    payload = generate_payload()

    # Регистрация
    register_response = requests.post(REGISTER_USER_URL, json=payload)
    assert register_response.status_code == 200, (
        f"Не удалось зарегистрировать пользователя: {register_response.text}"
    )

    # Логин для получения токена
    login_response = requests.post(LOGIN_USER_URL, json={
        "email": payload["email"],
        "password": payload["password"]
    })
    assert login_response.status_code == 200, (
        f"Не удалось авторизовать пользователя: {login_response.text}"
    )

    token = login_response.json().get("accessToken")
    assert token, "В ответе нет accessToken"

    yield payload, token  # возвращаем payload и токен для теста

    # Удаление пользователя (постусловие)
    headers = {"Authorization": token}
    delete_response = requests.delete(DELETE_USER_URL, headers=headers, json=payload)
    assert delete_response.status_code in [200, 202], (
        f"Не удалось удалить пользователя: {delete_response.text}"
    )
