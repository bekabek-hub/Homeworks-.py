import sqlite3

DB_NAME = "books.db"


def drop_table():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("DROP TABLE IF EXISTS books")


def create_table():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                author TEXT,
                publication_year INTEGER,
                genre TEXT,
                number_of_pages INTEGER,
                number_of_copies INTEGER
            )
        """)


def insert_books(books):
    with sqlite3.connect(DB_NAME) as conn:
        conn.executemany("""
            INSERT INTO books (name, author, publication_year, genre,
                               number_of_pages, number_of_copies)
            VALUES (?, ?, ?, ?, ?, ?)
        """, books)


def get_all_books():
    with sqlite3.connect(DB_NAME) as conn:
        return conn.execute("SELECT * FROM books").fetchall()


def get_books_by_author(author):
    with sqlite3.connect(DB_NAME) as conn:
        return conn.execute(
            "SELECT * FROM books WHERE author = ?", (author,)
        ).fetchall()


def delete_book_by_id(book_id):
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("DELETE FROM books WHERE id = ?", (book_id,))


def print_books(books):
    for book in books:
        print(book)


if __name__ == "__main__":
    books = [
        ("Война и мир", "Лев Толстой", 1869, "Роман", 1300, 5),
        ("Анна Каренина", "Лев Толстой", 1877, "Роман", 864, 4),
        ("Преступление и наказание", "Фёдор Достоевский", 1866, "Роман", 672, 6),
        ("Идиот", "Фёдор Достоевский", 1869, "Роман", 640, 3),
        ("Мастер и Маргарита", "Михаил Булгаков", 1967, "Роман", 480, 7),
        ("Собачье сердце", "Михаил Булгаков", 1925, "Повесть", 160, 4),
        ("Евгений Онегин", "Александр Пушкин", 1833, "Роман в стихах", 240, 8),
        ("Капитанская дочка", "Александр Пушкин", 1836, "Повесть", 192, 5),
        ("Мёртвые души", "Николай Гоголь", 1842, "Поэма", 352, 3),
        ("Отцы и дети", "Иван Тургенев", 1862, "Роман", 288, 4),
    ]

    drop_table()
    create_table()
    insert_books(books)

    print_books(get_all_books())

    author = input("\nАвтор для поиска: ")
    print_books(get_books_by_author(author))

    book_id = int(input("\nID книги для удаления: "))
    delete_book_by_id(book_id)

    print("\nСписок после удаления:")
    print_books(get_all_books())