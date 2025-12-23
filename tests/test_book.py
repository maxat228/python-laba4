import pytest
from src.book import Book


def test_create_book_success():
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "9785699120147")
    assert book.title == "Война и мир"
    assert book.author == "Лев Толстой"
    assert book.year == 1869


def test_book_equality_same_isbn():
    book1 = Book("Книга", "Автор", 2000, "Жанр", "1234567890123")
    book2 = Book("Другая", "Автор", 2001, "Жанр", "1234567890123")
    assert book1 == book2


def test_book_inequality_different_isbn():
    book1 = Book("Книга", "Автор", 2000, "Жанр", "1234567890123")
    book2 = Book("Книга", "Автор", 2000, "Жанр", "9876543210123")
    assert book1 != book2


def test_contains_word_in_title():
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "9785699120147")
    assert "война" in book
    assert "ВОЙНА" in book


def test_contains_word_in_author():
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "9785699120147")
    assert "толстой" in book
    assert "Лев" in book


def test_not_contains():
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "9785699120147")
    assert "Пушкин" not in book


def test_str_representation():
    book = Book("Война и мир", "Лев Толстой", 1869, "Роман", "9785699120147")
    assert str(book) == '"Война и мир (Лев Толстой, 1869)"'


def test_repr_representation():
    book = Book("Книга", "Автор", 2000, "Жанр", "1234567890123")
    assert "Book(" in repr(book)


def test_empty_title_error():
    with pytest.raises(ValueError):
        Book("", "Автор", 2000, "Жанр", "1234567890123")


def test_title_only_spaces_error():
    with pytest.raises(ValueError):
        Book("   ", "Автор", 2000, "Жанр", "1234567890123")


def test_wrong_year_type_error():
    with pytest.raises(TypeError):
        Book("Книга", "Автор", "2000", "Жанр", "1234567890123")


def test_isbn_too_short_error():
    with pytest.raises(ValueError):
        Book("Книга", "Автор", 2000, "Жанр", "123")
