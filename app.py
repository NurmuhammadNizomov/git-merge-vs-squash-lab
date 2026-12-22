"""Simple demo application for Git Merge vs Squash and Merge lab."""


def greet(name: str = "Mehmon") -> str:
    """Foydalanuvchi uchun asosiy salomlashish xabarini qaytaradi."""
    return f"Assalomu alaykum, {name}!"


def main() -> None:
    print(greet("Nurmuhammad"))


if __name__ == "__main__":
    main()
