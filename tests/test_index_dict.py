import pytest
from src.book import Book
from src.book_collections import IndexDict


@pytest.fixture
def sample_books():
    return [
        Book("Книга 1", "Автор А", 2000, "Жанр", "1111111111111"),
        Book("Книга 2", "Автор А", 2001, "Жанр", "2222222222222"),
        Book("Книга 3", "Автор Б", 2000, "Жанр", "3333333333333"),
    ]


@pytest.fixture
def index(sample_books):
    idx = IndexDict()
    for book in sample_books:
        idx.add_to_index(book)
    return idx


def test_create_empty():
    idx = IndexDict()
    assert len(idx) == 0


def test_add_single_book():
    idx = IndexDict()
    book = Book("Книга", "Автор", 2000, "Жанр", "1234567890123")
    idx.add_to_index(book)
    assert len(idx) == 1
    assert book in idx


def test_get_by_isbn_existing(index, sample_books):
    book = sample_books[0]
    found = index.get_by_isbn(book.isbn)
    assert found == book


def test_get_by_isbn_nonexistent(index):
    found = index.get_by_isbn("0000000000000")
    assert found is None


def test_get_by_author_multiple(index):
    books = index.get_by_author("Автор А")
    assert len(books) == 2


def test_get_by_author_nonexistent(index):
    books = index.get_by_author("Неизвестный")
    assert books == []


def test_get_by_year_multiple(index):
    books = index.get_by_year(2000)
    assert len(books) == 2


def test_get_by_year_nonexistent(index):
    books = index.get_by_year(2100)
    assert books == []


def test_contains_book(index, sample_books):
    for book in sample_books:
        assert book in index


def test_contains_author(index):
    assert "Автор А" in index
    assert "Автор Б" in index
    assert "Неизвестный" not in index


def test_contains_year(index):
    assert 2000 in index
    assert 2001 in index
    assert 2100 not in index


def test_remove_book(index, sample_books):
    book = sample_books[0]
    index.remove_from_index(book)
    assert book not in index
    assert len(index) == 2


def test_clear(index):
    index.clear()
    assert len(index) == 0
    assert len(index._by_isbn) == 0
    assert len(index._by_author) == 0
    assert len(index._by_year) == 0
