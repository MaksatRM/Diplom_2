import random
import string

from data import UserData


def generate_random_email():
    random_part = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"maksat_{random_part}@yandex.ru"


def generate_user_data():
    return {
        "email": generate_random_email(),
        "password": UserData.PASSWORD,
        "name": UserData.NAME
    }


def get_authorization_header(access_token):
    return {
        "Authorization": access_token
    }