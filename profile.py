"""User profile page helpers."""


def render_profile_header(username: str) -> str:
    """Profil sahifasi sarlavhasini chiqaradi."""
    return f"<h1>Profiel: {username}</h1>"
