from __future__ import annotations

import uuid
import random
import string


def unique_email(domain: str = "example.com") -> str:
    """Генерирует уникальный e-mail для регистрации тестовых пользователей."""
    return f"auto_{uuid.uuid4().hex[:10]}@{domain}"


def strong_password(length: int = 10) -> str:
    """Простой генератор «сильного» пароля: буквы разного регистра + цифры."""
    length = max(length, 8)
    alphabet = string.ascii_lowercase + string.ascii_uppercase + string.digits

    base = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
    ]
    rest = [random.choice(alphabet) for _ in range(length - len(base))]
    pwd = base + rest
    random.shuffle(pwd)
    return "".join(pwd)


def random_name(prefix: str = "AutoUser") -> str:
    return f"{prefix}_{uuid.uuid4().hex[:6]}"
