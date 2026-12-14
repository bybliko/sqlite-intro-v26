import sqlite3
from contextlib import closing
from pathlib import Path


DATA = [
    ("Чистый берег", "Экология", 8),
    ("Посадка деревьев", "Экология", 16),
    ("Сбор макулатуры", "Экология", 10),
    ("Уборка парка", "Экология", 21),
    ("Сбор вещей", "Социальная помощь", 12),
    ("Доставка продуктов", "Социальная помощь", 6),
    ("Помощь приюту", "Социальная помощь", 14),
    ("Книжная ярмарка", "Культура", 9),
    ("Ночь в музее", "Культура", 18),
    ("Городской фестиваль", "Культура", 25),
]


def main():
    database = Path(__file__).resolve().with_name("app.db")
    with closing(sqlite3.connect(database)) as connection, connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS campaigns (
                id INTEGER PRIMARY KEY,
                name TEXT,
                category TEXT,
                value INTEGER
            )
        """)
        count = connection.execute("SELECT COUNT(*) FROM campaigns").fetchone()[0]
        if count == 0:
            connection.executemany(
                "INSERT INTO campaigns (name, category, value) VALUES (?, ?, ?)",
                DATA,
            )


if __name__ == "__main__":
    main()
