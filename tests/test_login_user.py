import allure

from data import Messages
from helpers import login_user, generate_random_email


@allure.feature("Логин пользователя")
class TestLoginUser:

    @allure.title("Вход под существующим пользователем")
    def test_login_existing_user_success(self, created_user):
        user, _ = created_user

        response = login_user(
            {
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
        response = login_user(
            {
                "email": generate_random_email(),
                "password": "wrong_password"
            }
        )
        response_body = response.json()

        assert response.status_code == 401
        assert response_body["success"] is False
        assert response_body["message"] == Messages.INCORRECT_LOGIN_OR_PASSWORD