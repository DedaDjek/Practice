from fastapi import APIRouter, HTTPException, Query, status
from typing import List, Optional
from .. import schemas
from ..db import crud

router = APIRouter(prefix="/books", tags=["books"])

@router.get("/", response_model=List[schemas.BookResponse])
def get_books(category_id: Optional[int] = Query(None, description="Фильтр по категории")):
    if category_id:
        category = crud.get_category(category_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Категория не найдена")
        return crud.get_books_by_category(category_id)
    return crud.get_all_books()

@router.get("/{book_id}", response_model=schemas.BookResponse)
def get_book(book_id: int):
    book = crud.get_book(book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
    return book

@router.post("/", response_model=schemas.BookResponse, status_code=status.HTTP_201_CREATED)
def create_book(book: schemas.BookCreate):
    category = crud.get_category(book.category_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Категория не существует")
    
    return crud.create_book(
        title=book.title,
        price=book.price,
        category_id=book.category_id,
        description=book.description,
        url=book.url
    )

@router.put("/{book_id}", response_model=schemas.BookResponse)
def update_book(book_id: int, book: schemas.BookUpdate):
    existing = crud.get_book(book_id)
    if not existing:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
    
    if book.category_id is not None:
        category = crud.get_category(book.category_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Категория не существует")
    
    update_data = {k: v for k, v in book.dict().items() if v is not None}
    updated = crud.update_book(book_id, **update_data)
    return updated

@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int):
    deleted = crud.delete_book(book_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Книга не найдена")
    return None