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


def show_rows(title, rows):
    print(f"\n{title}")
    for row in rows:
        print(row)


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
        show_rows("Все записи", connection.execute(
            "SELECT * FROM campaigns ORDER BY id"
        ))
        show_rows("Выбранная категория — Экология", connection.execute(
            "SELECT * FROM campaigns WHERE category = ? ORDER BY id",
            ("Экология",),
        ))
        show_rows("Фильтр — больше 10 волонтёров", connection.execute(
            "SELECT * FROM campaigns WHERE value > ? ORDER BY id",
            (10,),
        ))
        show_rows("Сортировка — по убыванию числа волонтёров", connection.execute(
            "SELECT * FROM campaigns ORDER BY value DESC, id ASC"
        ))

        connection.execute("UPDATE campaigns SET value = ? WHERE id = ?", (13, 1))
        show_rows("После изменения количества волонтёров у записи № 1", connection.execute(
            "SELECT * FROM campaigns WHERE id = ?", (1,)
        ))

        connection.execute("DELETE FROM campaigns WHERE id = ?", (8,))
        show_rows("После удаления записи № 8", connection.execute(
            "SELECT * FROM campaigns ORDER BY id"
        ))


if __name__ == "__main__":
    main()
