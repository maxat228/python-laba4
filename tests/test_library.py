# test_library.py
import pytest
from src.book import Book
from src.library import Library


@pytest.fixture
def sample_books():
    return [
        Book("Война и мир", "Лев Толстой", 1869, "Роман", "9785699120147"),
        Book("Анна Каренина", "Лев Толстой", 1877, "Роман", "9785699120154"),
        Book("1984", "Джордж Оруэлл", 1949, "Антиутопия", "9785170901866"),
        Book("Скотный двор", "Джордж Оруэлл", 1945, "Сатира", "9785170901873"),
        Book("Гарри Поттер", "Джоан Роулинг", 1997, "Фэнтези", "9785389016231"),
    ]


@pytest.fixture
def empty_library():
    return Library()


@pytest.fixture
def filled_library(sample_books):
    library = Library()
    for book in sample_books:
        library.add_book(book)
    return library


def test_create_empty_library(empty_library):
    assert len(empty_library) == 0
    assert str(empty_library) == "Библиотека пуста!"


def test_add_book(empty_library):
    book = Book("Книга", "Автор", 2000, "Жанр", "1234567890123")
    empty_library.add_book(book)
    assert len(empty_library) == 1
    assert book in empty_library


def test_remove_book(filled_library, sample_books):
    book = sample_books[0]
    filled_library.remove_book(book)
    assert len(filled_library) == 4
    assert book not in filled_library


def test_find_by_isbn(filled_library, sample_books):
    book = sample_books[0]
    found = filled_library.find_by_isbn(book.isbn)
    assert found == book


def test_find_by_author(filled_library):
    books = filled_library.find_by_author("Лев Толстой")
    assert len(books) == 2
    assert isinstance(books, type(filled_library.books))


def test_find_by_year(filled_library):
    books = filled_library.find_by_year(1949)
    assert len(books) == 1
    assert isinstance(books, type(filled_library.books))


def test_contains_book(filled_library, sample_books):
    for book in sample_books:
        assert book in filled_library


def test_contains_author(filled_library):
    assert "Лев Толстой" in filled_library
    assert "Джордж Оруэлл" in filled_library
    assert "Пушкин" not in filled_library


def test_get_all_books(filled_library, sample_books):
    all_books = filled_library.get_all_books()
    assert len(all_books) == len(sample_books)


def test_get_statistics(filled_library):
    stats = filled_library.get_statistics()
    assert stats["всего книг"] == 5
    assert stats["всего авторов"] == 3
    assert stats["диапазон лет"]["ранние"] == 1869
    assert stats["диапазон лет"]["поздние"] == 1997


def test_search_by_title(filled_library):
    results = filled_library.search("война")
    assert len(results) == 1
    assert "Война" in results[0].title


def test_search_by_author(filled_library):
    results = filled_library.search("оруэлл")
    assert len(results) == 2
    assert all("Оруэлл" in book.author for book in results)


def test_clear_library(filled_library):
    assert len(filled_library) > 0
    filled_library.clear()
    assert len(filled_library) == 0