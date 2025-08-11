from __future__ import annotations

import os, sys
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

import pytest
import allure

from src.client import ApiClient
from src.utils import unique_email, strong_password, random_name
from src import endpoints as ep


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", ep.BASE_URL)


@pytest.fixture()
def client(base_url: str) -> ApiClient:
    return ApiClient(base_url=base_url)


@pytest.fixture()
def user_data() -> dict:
    return {
        "email": unique_email("testmail.local"),
        "password": strong_password(10),
        "name": random_name(),
    }


@pytest.fixture()
def auth_client(client: ApiClient, user_data: dict):

    with allure.step("Регистрация пользователя"):
        resp = client.register(**user_data)
        assert resp.status_code in (200, 201), f"register failed: {resp.status_code} {resp.text}"
        assert resp.json().get("success") is True

    with allure.step("Логин пользователя"):
        resp = client.login(user_data["email"], user_data["password"])
        assert resp.status_code == 200, f"login failed: {resp.status_code} {resp.text}"
        token = ApiClient.extract_access_token(resp)
        assert token, f"no accessToken in response: {resp.text}"
        client.set_token(token)

    yield client, user_data

    try:
        client.me_delete()
    except Exception:
        pass


@pytest.fixture()
def any_ingredient_ids(client: ApiClient) -> list[str]:
    """Возвращает несколько валидных id ингредиентов (для создания заказа)."""
    with allure.step("Получение списка ингредиентов"):
        r = client.get_ingredients()
        assert r.status_code == 200, f"ingredients failed: {r.status_code} {r.text}"
        data = r.json().get("data") or []
        ids = [x["_id"] for x in data]
        return ids[:3]  

