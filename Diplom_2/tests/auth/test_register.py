from __future__ import annotations

import pytest
import allure


@allure.feature("Auth")
@allure.story("Register")
class TestRegister:

    def test_can_register_unique_user(self, client, user_data):
        resp = client.register(**user_data)
        assert resp.status_code in (200, 201), resp.text
        body = resp.json()
        assert body.get("success") is True
    
        assert ("accessToken" in body) or ("access_token" in body)

    def test_cannot_register_duplicate_user(self, client, user_data):
        first = client.register(**user_data)
        assert first.status_code in (200, 201), first.text
        dup = client.register(**user_data)
    
        assert dup.status_code == 403, dup.text
        body = dup.json()
        assert body.get("success") is False
        assert "message" in body

    @pytest.mark.parametrize("missing", ["email", "password", "name"])
    def test_register_missing_required_field(self, client, user_data, missing):
        payload = user_data.copy()
        payload.pop(missing)
        resp = client.register(**payload)
    
        assert resp.status_code == 403, resp.text
        body = resp.json()
        assert body.get("success") is False
        assert "message" in body
