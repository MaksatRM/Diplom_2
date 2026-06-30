import allure
import requests

import urls
from data import Messages


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user_success(self, created_user):
        user, _ = created_user

        response = requests.post(
            urls.LOGIN_USER,
            json={
                "email": user["email"],
                "password": user["password"]
            }
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["success"] is True
        assert "accessToken" in response_body
        assert "refreshToken" in response_body

    @allure.title("Вход с неверным логином и паролем")
    def test_login_with_wrong_email_and_password_returns_error(self):
        response = requests.post(
            urls.LOGIN_USER,
            json={
                "email": "wrong_user@yandex.ru",
                "password": "wrong_password"
            }
        )
        response_body = response.json()

        assert response.status_code == 401
        assert response_body["success"] is False
        assert response_body["message"] == Messages.INCORRECT_LOGIN_OR_PASSWORD