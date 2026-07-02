import pytest

from helpers import create_user, delete_user, generate_user_data


@pytest.fixture
def tokens_for_delete():
    tokens = []

    yield tokens

    for token in tokens:
        if token:
            delete_user(token)


@pytest.fixture
def created_user():
    user = generate_user_data()
    response = create_user(user)
    access_token = response.json().get("accessToken")

    yield user, access_token

    if access_token:
        delete_user(access_token)