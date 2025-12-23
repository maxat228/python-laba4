import pytest
from src.book import Book
from src.book_collections import BookCollection


@pytest.fixture
def sample_books():
    return [
        Book("Книга 1", "Автор 1", 2000, "Жанр", "1111111111111"),
        Book("Книга 2", "Автор 2", 2001, "Жанр", "2222222222222"),
        Book("Книга 3", "Автор 3", 2002, "Жанр", "3333333333333"),
    ]


def test_create_empty():
    collection = BookCollection()
    assert len(collection) == 0
    assert str(collection) == "Коллекция пуста!"


def test_create_with_books(sample_books):
    collection = BookCollection(sample_books)
    assert len(collection) == 3


def test_add_book():
    collection = BookCollection()
    book = Book("Книга", "Автор", 2000, "Жанр", "1234567890123")
    collection.add_book(book)
    assert len(collection) == 1
    assert book in collection


def test_remove_by_object(sample_books):
    collection = BookCollection(sample_books)
    book = sample_books[0]
    collection.remove_book(book)
    assert len(collection) == 2
    assert book not in collection


def test_remove_by_index(sample_books):
    collection = BookCollection(sample_books)
    collection.remove_book(0)
    assert len(collection) == 2


def test_remove_nonexistent_object(sample_books):
    collection = BookCollection(sample_books)
    nonexistent = Book("Нет", "Автор", 2000, "Жанр", "0000000000000")
    with pytest.raises(ValueError):
        collection.remove_book(nonexistent)


def test_getitem_by_index(sample_books):
    collection = BookCollection(sample_books)
    assert collection[0] == sample_books[0]
    assert collection[-1] == sample_books[-1]


def test_getitem_slice(sample_books):
    collection = BookCollection(sample_books)
    slice_result = collection[0:2]
    assert isinstance(slice_result, BookCollection)
    assert len(slice_result) == 2


def test_getitem_slice_returns_new_object(sample_books):
    collection = BookCollection(sample_books)
    sliced = collection[:]
    assert sliced is not collection
    assert len(sliced) == len(collection)


def test_iteration(sample_books):
    collection = BookCollection(sample_books)
    books = list(collection)
    assert len(books) == len(sample_books)


def test_add_collections(sample_books):
    col1 = BookCollection(sample_books[:2])
    col2 = BookCollection(sample_books[2:])
    combined = col1 + col2
    assert len(combined) == len(sample_books)


def test_collection_equality():
    book1 = Book("Книга", "Автор", 2000, "Жанр", "1234567890123")
    book2 = Book("Книга", "Автор", 2000, "Жанр", "1234567890123")
    col1 = BookCollection([book1])
    col2 = BookCollection([book2])
    assert col1 == col2
