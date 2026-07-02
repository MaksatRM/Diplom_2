import allure
import pytest

from data import Messages
from helpers import create_user, generate_user_data


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, tokens_for_delete):
        user_data = generate_user_data()

        response = create_user(user_data)
        response_body = response.json()

        access_token = response_body.get("accessToken")
        tokens_for_delete.append(access_token)

        assert response.status_code == 200
        assert response_body["success"] is True
        assert "accessToken" in response_body
        assert "refreshToken" in response_body

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_returns_error(self, created_user):
        user, _ = created_user

        response = create_user(user)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body["success"] is False
        assert response_body["message"] == Messages.USER_ALREADY_EXISTS

    @allure.title("Создание пользователя без обязательного поля")
    @pytest.mark.parametrize(
        "field",
        [
            "email",
            "password",
            "name",
        ],
    )
    def test_create_user_without_required_field_returns_error(self, field):
        user_data = generate_user_data()
        user_data.pop(field)

        response = create_user(user_data)
        response_body = response.json()

        assert response.status_code == 403
        assert response_body["success"] is False
        assert response_body["message"] == Messages.REQUIRED_FIELDS