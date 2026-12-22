"""Login form and validation helpers."""


def render_login_form() -> str:
    """Oddiy login formasi HTML shablonini qaytaradi."""
    return "<form><input name='email' /><input name='password' type='password' /></form>"


def submit_login(email: str, password: str) -> dict[str, str]:
    """Login so'rovini qabul qiladi."""
    return {"status": "ok", "email": email, "has_password": str(bool(password))}
