# Запуск проекта
1. Клонировать репозиторий
2. Установить зависимости
    pip install -r requirements.txt
3. Создать файл .env на примере:
    DB_HOST=localhost
    DB_PORT=5432
    DB_NAME=books_db
    DB_USER=your_user
    DB_PASSWORD=your_password
4. Инициализировать базу данных
    python app/db/init_db.py
5. Запустить сервер
    uvicorn app.main:app --reload
6. Открыть ссылку и дописать /docs