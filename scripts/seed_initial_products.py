from __future__ import annotations

from sqlalchemy import text

from app.database import engine


def main() -> None:
    statements = [
        "INSERT INTO product (title, price, count) VALUES ('Notebook', 199.99, 3)",
        "INSERT INTO product (title, price, count) VALUES ('Keyboard', 89.5, 7)",
    ]

    with engine.begin() as connection:
        for statement in statements:
            connection.execute(text(statement))


if __name__ == "__main__":
    main()
