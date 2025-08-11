from __future__ import annotations

import allure
from src.client import ApiClient


@allure.feature("Auth")
@allure.story("Login")
class TestLogin:

    def test_login_ok(self, client, user_data):
    
        reg = client.register(**user_data)
        assert reg.status_code in (200, 201), reg.text

    
        resp = client.login(user_data["email"], user_data["password"])
        assert resp.status_code == 200, resp.text
        token = ApiClient.extract_access_token(resp)
        assert token, f"no accessToken in response: {resp.text}"

    def test_login_wrong_email(self, client):
    
        resp = client.login("not_exists@example.com", "WrongPass123!")
        assert resp.status_code == 401, resp.text
        body = resp.json()
        assert body.get("success") is False
        assert "message" in body

    def test_login_wrong_password(self, client, user_data):
    
        reg = client.register(**user_data)
        assert reg.status_code in (200, 201), reg.text

    
        resp = client.login(user_data["email"], "TotallyWrong123!")
        assert resp.status_code == 401, resp.text
        body = resp.json()
        assert body.get("success") is False
        assert "message" in body
