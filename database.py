import sqlite3

def connect_db():
    conn = sqlite3.connect("library.db")
    return conn

def create_table():
    conn = connect_db()
    cursor =conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            book_id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            quantity INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()

    print("Books table created successfully!")

def add_book(title, author, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO books (title, author, quantity)
        VALUES (?, ?, ?)
    """, (title, author, quantity))

    conn.commit()
    conn.close()

    print("Book added successfully!")

def view_books():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    conn.close()

    return books

def search_book(book_name):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM books
        WHERE title LIKE ?
    """, ('%' + book_name + '%',))

    books = cursor.fetchall()

    conn.close()

    return books

def update_book(book_id, title, author, quantity):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE books
        SET title = ?, author = ?, quantity = ?
        WHERE book_id = ?
    """, (title, author, quantity, book_id))

    conn.commit()
    conn.close()

    print("Book updated successfully!")

def delete_book(book_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM books
        WHERE book_id = ?
    """, (book_id,))

    conn.commit()
    conn.close()

    print("Book deleted successfully!")