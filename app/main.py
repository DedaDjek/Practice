from db.crud import *

def main():
    categories = get_all_categories()
    print("Категории:")
    for category in categories:
        print(f"  {category.id}: {category.title}")
    
    books = get_all_books()
    print("\nКниги:")
    for book in books:
        category_name = book.category.title if book.category else "Без категории"
        print(f"  {book.id}: {book.title} - {book.price} руб. ({category_name})")
        if book.description:
            print(f"Описание: {book.description}")
        if book.url:
            print(f"Ссылка: {book.url}")


if __name__ == "__main__":
    main()