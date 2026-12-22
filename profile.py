"""User profile page helpers."""


def render_profile_header(username: str) -> str:
    """Profil sahifasi sarlavhasini chiqaradi."""
    return f"<h1>Profile: {username}</h1>"


def upload_avatar(filename: str) -> str:
    """Avatar fayl nomini tekshirib saqlangan yo'lini qaytaradi."""
    allowed_ext = (".png", ".jpg", ".jpeg", ".webp")
    if not filename.lower().endswith(allowed_ext):
        raise ValueError("Faqat PNG, JPG yoki WEBP rasm yuklash mumkin")
    return f"/uploads/avatars/{filename}"
