import random
import string

import allure
import requests

import urls
from data import UserData


@allure.step("Генерация случайного email")
def generate_random_email():
    random_part = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"maksat_{random_part}@yandex.ru"


@allure.step("Генерация данных пользователя")
def generate_user_data():
    return {
        "email": generate_random_email(),
        "password": UserData.PASSWORD,
        "name": UserData.NAME
    }


@allure.step("Получение заголовка авторизации")
def get_authorization_header(access_token):
    return {
        "Authorization": access_token
    }


@allure.step("Создание пользователя")
def create_user(user_data):
    return requests.post(urls.CREATE_USER, json=user_data)


@allure.step("Удаление пользователя")
def delete_user(access_token):
    return requests.delete(
        urls.DELETE_USER,
        headers=get_authorization_header(access_token)
    )


@allure.step("Авторизация пользователя")
def login_user(login_data):
    return requests.post(urls.LOGIN_USER, json=login_data)


@allure.step("Получение списка ингредиентов")
def get_ingredients():
    return requests.get(urls.INGREDIENTS)


@allure.step("Получение id ингредиентов")
def get_ingredient_ids():
    response = get_ingredients()
    ingredients = response.json()["data"]

    return [ingredients[0]["_id"], ingredients[1]["_id"]]


@allure.step("Создание заказа")
def create_order(order_data, access_token=None):
    headers = get_authorization_header(access_token) if access_token else None

    return requests.post(
        urls.CREATE_ORDER,
        headers=headers,
        json=order_data
    )