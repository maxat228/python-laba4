import random
import sys
import os
from typing import List

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from src.book import Book
from src.library import Library


def run_simulation(steps: int = 20, seed: int | None = None) -> None:
    if seed is not None:
        random.seed(seed)

    print("=" * 50)
    print(f"ЗАПУСК СИМУЛЯЦИИ БИБЛИОТЕКИ")
    print(f"Шагов: {steps}, Seed: {seed}")
    print("=" * 50)

    library = Library()

    initial_books = _create_initial_books()
    for book in initial_books:
        library.add_book(book)

    print(f"\nНачальное состояние: {len(library)} книг")

    for step in range(1, steps + 1):
        print(f"\n--- Шаг {step}/{steps} ---")

        event = random.choice(_get_available_events())

        if event == "add_random_book":
            _event_add_random_book(library, step)
        elif event == "remove_random_book":
            _event_remove_random_book(library, step)
        elif event == "search_by_author":
            _event_search_by_author(library, step)
        elif event == "search_by_year":
            _event_search_by_year(library, step)
        elif event == "search_nonexistent":
            _event_search_nonexistent(library, step)
        elif event == "get_statistics":
            _event_get_statistics(library, step)
        elif event == "search_by_query":
            _event_search_by_query(library, step)

        print(f"Книг в библиотеке: {len(library)}")

    print("\n" + "=" * 50)
    print("ИТОГИ СИМУЛЯЦИИ")
    print("=" * 50)
    print(f"Всего книг: {len(library)}")
    print(f"Всего авторов: {len(library.get_all_authors())}")
    print(f"Годы публикаций: {library.get_all_years()}")


def _create_initial_books() -> List[Book]:
    return [
        Book("Война и мир", "Лев Толстой", 1869, "Роман", "9785699120147"),
        Book("Преступление и наказание", "Федор Достоевский", 1866, "Роман", "9785170906359"),
        Book("Мастер и Маргарита", "Михаил Булгаков", 1967, "Роман", "9785170902924"),
        Book("1984", "Джордж Оруэлл", 1949, "Антиутопия", "9785170901866"),
        Book("Гарри Поттер", "Джоан Роулинг", 1997, "Фэнтези", "9785389016231"),
    ]


def _get_available_events() -> List[str]:
    return [
        "add_random_book",
        "remove_random_book",
        "search_by_author",
        "search_by_year",
        "search_nonexistent",
        "get_statistics",
        "search_by_query",
    ]


def _event_add_random_book(library: Library, step: int) -> None:
    titles = ["Тайна", "Путешествие", "Мечта", "Открытие", "Приключение"]
    authors = ["Алексей Петров", "Мария Сидорова", "Иван Иванов", "Анна Смирнова"]
    genres = ["Роман", "Фантастика", "Детектив", "Поэзия", "Драма"]

    title = f"{random.choice(titles)} {step}"
    author = random.choice(authors)
    year = random.randint(1900, 2024)
    genre = random.choice(genres)
    isbn = f"978{random.randint(1000000000, 9999999999)}"

    new_book = Book(title, author, year, genre, isbn)
    library.add_book(new_book)

    print(f"Добавлена книга: '{title}' ({author}, {year})")


def _event_remove_random_book(library: Library, step: int) -> None:
    if len(library) == 0:
        print("Нечего удалять: библиотека пуста")
        return

    all_books = library.get_all_books()
    if all_books:
        book_to_remove = random.choice(all_books)
        library.remove_book(book_to_remove)
        print(f"Удалена книга: '{book_to_remove.title}'")
    else:
        print("Нечего удалять")


def _event_search_by_author(library: Library, step: int) -> None:
    authors = library.get_all_authors()
    if not authors:
        print("Нет авторов для поиска")
        return

    author = random.choice(authors)
    books = library.find_by_author(author)

    print(f"Поиск по автору '{author}': найдено {len(books)} книг")
    for book in books[:3]:
        print(f"   - {book.title} ({book.year})")


def _event_search_by_year(library: Library, step: int) -> None:
    years = library.get_all_years()
    if not years:
        print("Нет годов для поиска")
        return

    year = random.choice(years)
    books = library.find_by_year(year)

    print(f"Поиск по году {year}: найдено {len(books)} книг")
    for book in books[:3]:
        print(f"   - {book.title} ({book.author})")


def _event_search_nonexistent(library: Library, step: int) -> None:
    fake_isbn = f"000{random.randint(1000000000, 9999999999)}"
    book = library.find_by_isbn(fake_isbn)

    if book is None:
        print(f"Поиск несуществующего ISBN {fake_isbn}: не найдено")
    else:
        print(f"Неожиданно найдена книга по ISBN {fake_isbn}")

    fake_authors = ["Неизвестный Автор", "Писатель Х", "Аноним"]
    fake_author = random.choice(fake_authors)
    books = library.find_by_author(fake_author)

    print(f"Поиск автора '{fake_author}': найдено {len(books)} книг")


def _event_get_statistics(library: Library, step: int) -> None:
    stats = library.get_statistics()

    print("Статистика библиотеки:")
    print(f"   Всего книг: {stats['всего книг']}")
    print(f"   Всего авторов: {stats['всего авторов']}")

    if stats["диапазон лет"]["ранние"]:
        print(f"   Годы: от {stats['диапазон лет']['ранние']} до {stats['диапазон лет']['поздние']}")


def _event_search_by_query(library: Library, step: int) -> None:
    queries = ["война", "любовь", "тайна", "приключение", "жизнь"]
    query = random.choice(queries)

    results = library.search(query)

    print(f"Поиск по запросу '{query}': найдено {len(results)} книг")
    for book in results[:3]:
        print(f"   - {book.title} ({book.author})")


if __name__ == "__main__":
    run_simulation(steps=10, seed=42)
