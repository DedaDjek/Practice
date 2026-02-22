from db.crud import *
from db.db import init_db

def init_data():
    init_db()
    
    fiction = create_category("Художественная литература")
    fantasy = create_category("Фэнтези")
    
    create_book(
        title="Война и мир",
        price=599.99,
        category_id=fiction.id,
        description="Роман-эпопея Льва Толстого",
        url="https://buybooks.com/war-and-peace"
    )
    create_book(
        title="Преступление и наказание",
        price=450.50,
        category_id=fiction.id,
        description="Роман Фёдора Достоевского",
        url="https://buybooks.com/crime-and-punishment"
    )
    create_book(
        title="Мастер и Маргарита",
        price=520.00,
        category_id=fiction.id,
        description="Роман Михаила Булгакова",
        url="https://buybooks.com/master-and-margarita"
    )
    
    create_book(
        title="Властелин колец",
        price=1299.99,
        category_id=fantasy.id,
        description="Эпическое фэнтези Дж. Р. Р. Толкина",
        url="https://buybooks.com/lotr"
    )
    create_book(
        title="Гарри Поттер и философский камень",
        price=720.50,
        category_id=fantasy.id,
        description="Первая книга о Гарри Поттере",
        url="https://buybooks.com/harry-potter-1"
    )
    create_book(
        title="Игра престолов",
        price=950.00,
        category_id=fantasy.id,
        description="Первая книга цикла Песнь Льда и Огня",
        url="https://buybooks.com/game-of-thrones"
    )


if __name__ == "__main__":
    init_data()
    print("Данные успешно добавлены")