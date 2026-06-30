import allure
import requests

import urls
from data import Messages
from helpers import get_authorization_header


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией")
    def test_create_order_with_authorization_success(self, created_user, ingredient_ids):
        _, access_token = created_user

        response = requests.post(
            urls.CREATE_ORDER,
            headers=get_authorization_header(access_token),
            json={"ingredients": ingredient_ids}
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["success"] is True
        assert "order" in response_body
        assert "number" in response_body["order"]

    @allure.title("Создание заказа без авторизации")
    def test_create_order_without_authorization_success(self, ingredient_ids):
        response = requests.post(
            urls.CREATE_ORDER,
            json={"ingredients": ingredient_ids}
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["success"] is True
        assert "order" in response_body

    @allure.title("Создание заказа с ингредиентами")
    def test_create_order_with_ingredients_success(self, ingredient_ids):
        response = requests.post(
            urls.CREATE_ORDER,
            json={"ingredients": ingredient_ids}
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["success"] is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_returns_error(self):
        response = requests.post(
            urls.CREATE_ORDER,
            json={"ingredients": []}
        )
        response_body = response.json()

        assert response.status_code == 400
        assert response_body["success"] is False
        assert response_body["message"] == Messages.INGREDIENT_IDS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиента")
    def test_create_order_with_invalid_ingredient_hash_returns_bad_request(self):
        response = requests.post(
            urls.CREATE_ORDER,
            json={"ingredients": ["60d3b41abdacab0026a733c0"]}
        )

        assert response.status_code == 400