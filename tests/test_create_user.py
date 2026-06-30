import allure
import requests

import urls
from data import Messages


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, user_data):
        response = requests.post(urls.CREATE_USER, json=user_data)
        response_body = response.json()

        access_token = response_body.get("accessToken")

        assert response.status_code == 200
        assert response_body["success"] is True
        assert "accessToken" in response_body
        assert "refreshToken" in response_body

        if access_token:
            requests.delete(
                urls.DELETE_USER,
                headers={"Authorization": access_token}
            )

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_error(self, created_user):
        user, _ = created_user

        response = requests.post(urls.CREATE_USER, json=user)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body["success"] is False
        assert response_body["message"] == Messages.USER_ALREADY_EXISTS

    @allure.title("Создание пользователя без обязательного поля")
    def test_create_user_without_required_field_returns_error(self, user_data):
        user_data.pop("email")

        response = requests.post(urls.CREATE_USER, json=user_data)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body["success"] is False
        assert response_body["message"] == Messages.REQUIRED_FIELDS