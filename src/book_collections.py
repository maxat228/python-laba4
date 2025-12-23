from typing import List, Optional, Union, Iterator
from src.book import Book


class BookCollection:
    def __init__(self, books: Optional[List[Book]] = None) -> None:
        self._books = books if books else []

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def remove_book(self, key: Union[int, Book]) -> None:
        if isinstance(key, int):
            try:
                del self._books[key]
            except IndexError:
                raise IndexError(f"Нет книги с индексом {key}")
        elif isinstance(key, Book) and key in self._books:
            self._books.remove(key)
        else:
            raise ValueError("Такой книги нет в коллекции!")

    def __len__(self) -> int:
        return len(self._books)

    def __iter__(self) -> Iterator[Book]:
        return iter(self._books)

    def __getitem__(self, index: Union[int, slice]) -> Union[Book, "BookCollection"]:
        if isinstance(index, slice):
            return BookCollection(self._books[index])
        return self._books[index]

    def __add__(self, other: "BookCollection") -> "BookCollection":
        return BookCollection(self._books + other._books)

    def __setitem__(self, index: int, value: Book) -> None:
        if not isinstance(index, int):
            raise TypeError(f"Ключ должен быть int, а не {type(index).__name__}!")

        if not isinstance(value, Book):
            raise TypeError(f"Ожидается Book, а не {type(value).__name__}!")

        if not (-len(self) <= index < len(self)):
            raise ValueError("Ключ вне диапазона!")
        self._books[index] = value

    def __contains__(self, item: Book) -> bool:
        return item in self._books

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._books})"

    def __str__(self) -> str:
        if not self._books:
            return "Коллекция пуста!"
        return f"{', '.join([str(i) for i in self._books])}"

    def __eq__(self, other: "BookCollection") -> bool:
        if not isinstance(other, BookCollection):
            return False
        return self._books == other._books

    def clear(self) -> None:
        self._books.clear()


class IndexDict:
    def __init__(self) -> None:
        self._by_isbn = {}
        self._by_author = {}
        self._by_year = {}

    def __getitem__(self, key: Union[int, str]) -> Union[Book, List[Book]]:
        if isinstance(key, str) and len(key.replace("-", "")) in (10, 13):
            if key in self._by_isbn:
                return self._by_isbn[key]
            raise KeyError(f"ISBN {key} не найден")

        elif isinstance(key, str):
            return self._by_author.get(key, [])

        elif isinstance(key, int):
            return self._by_year.get(key, [])

        raise KeyError(f"Некорректный ключ! ({key})")

    def __len__(self) -> int:
        return len(self._by_isbn)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._by_isbn})"

    def __str__(self) -> str:
        return f"Индекс: {len(self)} книг"

    def add_to_index(self, book: Book) -> None:
        self._by_isbn[book.isbn] = book

        if book.author not in self._by_author:
            self._by_author[book.author] = []
        self._by_author[book.author].append(book)

        if book.year not in self._by_year:
            self._by_year[book.year] = []
        self._by_year[book.year].append(book)

    def remove_from_index(self, book: Book) -> None:
        if book.isbn in self._by_isbn:
            del self._by_isbn[book.isbn]

        if book.author in self._by_author:
            self._by_author[book.author].remove(book)
            if not self._by_author[book.author]:
                del self._by_author[book.author]

        if book.year in self._by_year:
            self._by_year[book.year].remove(book)
            if not self._by_year[book.year]:
                del self._by_year[book.year]

    def get_by_isbn(self, isbn: str) -> Book | None:
        return self._by_isbn.get(isbn)

    def get_by_author(self, author: str) -> List[Book]:
        return self._by_author.get(author, [])

    def get_by_year(self, year: int) -> List[Book]:
        return self._by_year.get(year, [])

    def clear(self) -> None:
        self._by_isbn.clear()
        self._by_author.clear()
        self._by_year.clear()

    def get_all_books(self) -> List[Book]:
        return list(self._by_isbn.values())

    def get_all_authors(self) -> List[str]:
        return list(self._by_author.keys())

    def get_all_years(self) -> List[int]:
        return list(self._by_year.keys())

    def __contains__(self, item: Union[str, Book, int]) -> bool:
        if isinstance(item, Book):
            return item.isbn in self._by_isbn
        elif isinstance(item, str) and len(item.replace("-", "")) in (10, 13) and "-" in item:
            return item in self._by_isbn
        elif isinstance(item, str):
            return item in self._by_author
        elif isinstance(item, int):
            return item in self._by_year
        return False

    def __iter__(self) -> Iterator[Book]:
        return iter(self._by_isbn.values())
