from dataclasses import dataclass
from typing import Optional, List


@dataclass
class Category:
    id: Optional[int] = None
    title: str = ''
    
    def __post_init__(self):
        if self.title:
            self.title = self.title.strip()
    
    @property
    def books(self) -> List['Book']:
        # Список книг в этой категории
        from .crud import get_books_by_category
        if self.id:
            return get_books_by_category(self.id)
        return []


@dataclass
class Book:
    id: Optional[int] = None
    title: str = ''
    description: str = ''
    price: float = 0.0
    url: str = ''
    category_id: Optional[int] = None
    
    def __post_init__(self):
        if self.title:
            self.title = self.title.strip()
        if self.description:
            self.description = self.description.strip()
        if self.url:
            self.url = self.url.strip()
        self.price = float(self.price) if self.price else 0.0
    
    @property
    def category(self) -> Optional[Category]:
        # Вернуть категорию
        from .crud import get_category
        if self.category_id:
            return get_category(self.category_id)
        return None
    
    @category.setter
    def category(self, category: Category):
        # Установить категорию
        if category and category.id:
            self.category_id = category.id


def dict_to_category(data: dict) -> Category:
    return Category(
        id=data.get('id'),
        title=data.get('title', '')
    )


def dict_to_book(data: dict) -> Book:
    return Book(
        id=data.get('id'),
        title=data.get('title', ''),
        description=data.get('description', ''),
        price=float(data.get('price', 0.0)),
        url=data.get('url', ''),
        category_id=data.get('category_id')
    )


def row_to_category(row) -> Optional[Category]:
    if not row:
        return None
    return Category(
        id=row['id'],
        title=row['title']
    )


def row_to_book(row) -> Optional[Book]:
    if not row:
        return None
    return Book(
        id=row['id'],
        title=row['title'],
        description=row['description'],
        price=float(row['price']),
        url=row['url'],
        category_id=row['category_id']
    )