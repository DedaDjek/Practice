from .db import execute_query, fetch_all, fetch_one, init_db
from .models import Category, Book, row_to_category, row_to_book

init_db()

def create_category(title: str) -> Category:
    query = "INSERT INTO categories (title) VALUES (%s) RETURNING id"
    cursor, conn = execute_query(query, (title.strip(),), return_cursor=True)
    category_id = cursor.fetchone()['id']
    cursor.close()
    conn.close()
    return get_category(category_id)

def get_category(category_id: int) -> Category | None:
    query = "SELECT * FROM categories WHERE id = %s"
    row = fetch_one(query, (category_id,))
    return row_to_category(row)

def get_category_by_title(title: str) -> Category | None:
    query = "SELECT * FROM categories WHERE title = %s"
    row = fetch_one(query, (title.strip(),))
    return row_to_category(row)

def get_all_categories() -> list[Category]:
    query = "SELECT * FROM categories ORDER BY title"
    rows = fetch_all(query)
    return [row_to_category(row) for row in rows]

def update_category(category_id: int, title: str) -> Category | None:
    query = "UPDATE categories SET title = %s WHERE id = %s"
    execute_query(query, (title.strip(), category_id))
    return get_category(category_id)

def delete_category(category_id: int) -> bool:
    query = "DELETE FROM categories WHERE id = %s"
    cursor, conn = execute_query(query, (category_id,), return_cursor=True)
    rowcount = cursor.rowcount
    cursor.close()
    conn.close()
    return rowcount > 0


def create_book(title: str, price: float, category_id: int, 
                description: str = '', url: str = '') -> Book:
    query = """
        INSERT INTO books (title, description, price, url, category_id)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id
    """
    cursor, conn = execute_query(query, (
        title.strip(),
        description.strip(),
        float(price),
        url.strip(),
        category_id
    ), return_cursor=True)
    book_id = cursor.fetchone()['id']
    cursor.close()
    conn.close()
    return get_book(book_id)

def get_book(book_id: int) -> Book | None:
    query = "SELECT * FROM books WHERE id = %s"
    row = fetch_one(query, (book_id,))
    return row_to_book(row)

def get_all_books() -> list[Book]:
    query = "SELECT * FROM books ORDER BY title"
    rows = fetch_all(query)
    return [row_to_book(row) for row in rows]

def get_books_by_category(category_id: int) -> list[Book]:
    query = "SELECT * FROM books WHERE category_id = %s ORDER BY title"
    rows = fetch_all(query, (category_id,))
    return [row_to_book(row) for row in rows]

def update_book(book_id: int, **kwargs) -> Book | None:
    allowed_fields = {'title', 'description', 'price', 'url', 'category_id'}
    updates = []
    values = []
    
    for field, value in kwargs.items():
        if field in allowed_fields:
            updates.append(f"{field} = %s")
            if field == 'price':
                values.append(float(value))
            else:
                values.append(str(value).strip() if value else '')
    
    if not updates:
        return get_book(book_id)
    
    query = f"UPDATE books SET {', '.join(updates)} WHERE id = %s"
    values.append(book_id)
    execute_query(query, tuple(values))
    return get_book(book_id)

def delete_book(book_id: int) -> bool:
    query = "DELETE FROM books WHERE id = %s"
    cursor, conn = execute_query(query, (book_id,), return_cursor=True)
    rowcount = cursor.rowcount
    cursor.close()
    conn.close()
    return rowcount > 0


def search_books_by_title(search_term: str) -> list[Book]:
    query = "SELECT * FROM books WHERE title ILIKE %s ORDER BY title"
    rows = fetch_all(query, (f'%{search_term}%',))
    return [row_to_book(row) for row in rows]

def get_books_in_price_range(min_price: float, max_price: float) -> list[Book]:
    query = "SELECT * FROM books WHERE price BETWEEN %s AND %s ORDER BY price"
    rows = fetch_all(query, (min_price, max_price))
    return [row_to_book(row) for row in rows]

def count_books_in_category(category_id: int) -> int:
    query = "SELECT COUNT(*) as count FROM books WHERE category_id = %s"
    row = fetch_one(query, (category_id,))
    return row['count'] if row else 0