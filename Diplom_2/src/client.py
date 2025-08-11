from __future__ import annotations

from typing import Optional, Dict, Any, List
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from . import endpoints as ep

DEFAULT_TIMEOUT = 20


class ApiClient:
    def __init__(self, base_url: str = ep.BASE_URL, token: Optional[str] = None, timeout: int = DEFAULT_TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.token = token
        self.timeout = timeout

        self.session = requests.Session()
        retries = Retry(
            total=3,
            connect=3,
            read=3,
            backoff_factor=0.5,
            status_forcelist=[500, 502, 503, 504],
            allowed_methods=frozenset({"GET", "POST", "PATCH", "DELETE"}),
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retries, pool_connections=10, pool_maxsize=10)
        self.session.mount("http://", adapter)
        self.session.mount("https://", adapter)

    def _join(self, path: str) -> str:
        if not path.startswith("/"):
            path = "/" + path
        return self.base_url + path

    def _headers(self, extra: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        headers: Dict[str, str] = {"Connection": "close"}  
        if self.token:
            tok = str(self.token)
            headers["Authorization"] = tok if tok.lower().startswith("bearer ") else f"Bearer {tok}"
        if extra:
            headers.update(extra)
        return headers

    def set_token(self, token: Optional[str]) -> None:
        self.token = token

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.session.get(self._join(path), headers=self._headers(), timeout=self.timeout, **kwargs)

    def post(self, path: str, json: Any = None, **kwargs) -> requests.Response:
        return self.session.post(self._join(path), json=json, headers=self._headers(), timeout=self.timeout, **kwargs)

    def patch(self, path: str, json: Any = None, **kwargs) -> requests.Response:
        return self.session.patch(self._join(path), json=json, headers=self._headers(), timeout=self.timeout, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.session.delete(self._join(path), headers=self._headers(), timeout=self.timeout, **kwargs)

    def register(self, email: Optional[str] = None, password: Optional[str] = None,
                 name: Optional[str] = None, **extra) -> requests.Response:
        payload: Dict[str, Any] = {}
        if email is not None:
            payload["email"] = email
        if password is not None:
            payload["password"] = password
        if name is not None:
            payload["name"] = name
        if extra:
            payload.update(extra)
        return self.post(ep.REGISTER, json=payload)

    def login(self, email: str, password: str) -> requests.Response:
        return self.post(ep.LOGIN, json={"email": email, "password": password})

    def me_get(self) -> requests.Response:
        return self.get(ep.USER)

    def me_patch(self, payload: Dict[str, Any]) -> requests.Response:
        return self.patch(ep.USER, json=payload)

    def me_delete(self) -> requests.Response:
        return self.delete(ep.USER)

    def get_ingredients(self) -> requests.Response:
        return self.get(ep.INGREDIENTS)

    def create_order(self, ingredient_ids: List[str]) -> requests.Response:
        return self.post(ep.ORDERS, json={"ingredients": ingredient_ids})

    def get_user_orders(self) -> requests.Response:
        return self.get(ep.ORDERS)

    @staticmethod
    def extract_access_token(resp: requests.Response) -> Optional[str]:
        try:
            data = resp.json()
        except Exception:
            return None
        return data.get("accessToken") or data.get("access_token")


