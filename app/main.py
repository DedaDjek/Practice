from fastapi import FastAPI
from .api import books, categories

app = FastAPI()

app.include_router(books.router)
app.include_router(categories.router)

@app.get("/health", tags=["health"])
def health_check():
    """Проверка работоспособности сервиса"""
    return {"status": "ok", "message": "Сервис работает"}
