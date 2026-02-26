from .db import get_session, init_db
from .models import Category, Book

init_db()

def create_category(title: str) -> Category:
    session = get_session()
    try:
        category = Category(title=title.strip())
        session.add(category)
        session.commit()
        session.refresh(category)
        return category
    finally:
        session.close()

def get_category(category_id: int) -> Category | None:
    session = get_session()
    try:
        return session.query(Category).filter(Category.id == category_id).first()
    finally:
        session.close()

def get_category_by_title(title: str) -> Category | None:
    session = get_session()
    try:
        return session.query(Category).filter(Category.title == title.strip()).first()
    finally:
        session.close()

def get_all_categories() -> list[Category]:
    session = get_session()
    try:
        return session.query(Category).order_by(Category.title).all()
    finally:
        session.close()

def update_category(category_id: int, title: str) -> Category | None:
    session = get_session()
    try:
        category = session.query(Category).filter(Category.id == category_id).first()
        if category:
            category.title = title.strip()
            session.commit()
            session.refresh(category)
        return category
    finally:
        session.close()

def delete_category(category_id: int) -> bool:
    session = get_session()
    try:
        category = session.query(Category).filter(Category.id == category_id).first()
        if category:
            session.delete(category)
            session.commit()
            return True
        return False
    finally:
        session.close()


def create_book(title: str, price: float, category_id: int, 
                description: str = '', url: str = '') -> Book:
    session = get_session()
    try:
        book = Book(
            title=title.strip(),
            description=description.strip(),
            price=float(price),
            url=url.strip(),
            category_id=category_id
        )
        session.add(book)
        session.commit()
        session.refresh(book)
        return book
    finally:
        session.close()

def get_book(book_id: int) -> Book | None:
    session = get_session()
    try:
        return session.query(Book).filter(Book.id == book_id).first()
    finally:
        session.close()

def get_all_books() -> list[Book]:
    session = get_session()
    try:
        return session.query(Book).order_by(Book.title).all()
    finally:
        session.close()

def get_books_by_category(category_id: int) -> list[Book]:
    session = get_session()
    try:
        return session.query(Book).filter(Book.category_id == category_id).order_by(Book.title).all()
    finally:
        session.close()

def update_book(book_id: int, **kwargs) -> Book | None:
    allowed_fields = {'title', 'description', 'price', 'url', 'category_id'}
    session = get_session()
    try:
        book = session.query(Book).filter(Book.id == book_id).first()
        if not book:
            return None
        
        for field, value in kwargs.items():
            if field in allowed_fields and value is not None:
                if field == 'price':
                    setattr(book, field, float(value))
                elif field in ('title', 'description', 'url'):
                    setattr(book, field, str(value).strip() if value else '')
                else:
                    setattr(book, field, value)
        
        session.commit()
        session.refresh(book)
        return book
    finally:
        session.close()

def delete_book(book_id: int) -> bool:
    session = get_session()
    try:
        book = session.query(Book).filter(Book.id == book_id).first()
        if book:
            session.delete(book)
            session.commit()
            return True
        return False
    finally:
        session.close()


def search_books_by_title(search_term: str) -> list[Book]:
    session = get_session()
    try:
        return session.query(Book).filter(Book.title.ilike(f'%{search_term}%')).order_by(Book.title).all()
    finally:
        session.close()

def get_books_in_price_range(min_price: float, max_price: float) -> list[Book]:
    session = get_session()
    try:
        return session.query(Book).filter(Book.price.between(min_price, max_price)).order_by(Book.price).all()
    finally:
        session.close()

def count_books_in_category(category_id: int) -> int:
    session = get_session()
    try:
        return session.query(Book).filter(Book.category_id == category_id).count()
    finally:
        session.close()