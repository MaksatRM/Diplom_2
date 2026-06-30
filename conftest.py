import pytest
import requests

import urls
from helpers import generate_user_data, get_authorization_header


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def created_user():
    user = generate_user_data()

    response = requests.post(urls.CREATE_USER, json=user)
    access_token = response.json().get("accessToken")

    yield user, access_token

    if access_token:
        requests.delete(
            urls.DELETE_USER,
            headers=get_authorization_header(access_token)
        )


@pytest.fixture
def ingredient_ids():
    response = requests.get(urls.INGREDIENTS)
    ingredients = response.json()["data"]

    return [ingredients[0]["_id"], ingredients[1]["_id"]]