from typing import Optional, List
from src.book import Book
from src.book_collections import BookCollection, IndexDict

class Library:
    def __init__(self) -> None:
        self.books = BookCollection()
        self.index = IndexDict()

    def add_book(self, book: Book) -> None:
        self.books.add_book(book)
        self.index.add_to_index(book)

    def remove_book(self, book: Book) -> None:
        self.books.remove_book(book)
        self.index.remove_from_index(book)

    def find_by_isbn(self, isbn: str) -> Optional[Book]:
        return self.index.get_by_isbn(isbn)

    def find_by_author(self, author: str) -> BookCollection:
        books_list = self.index.get_by_author(author)
        return BookCollection(books_list)

    def find_by_year(self, year: int) -> BookCollection:
        books_list = self.index.get_by_year(year)
        return BookCollection(books_list)

    def get_all_books(self) -> List[Book]:
        return self.index.get_all_books()

    def get_all_authors(self) -> List[str]:
        return self.index.get_all_authors()

    def get_all_years(self) -> List[int]:
        return self.index.get_all_years()

    def get_statistics(self) -> dict:
        return {"всего книг": len(self), "всего авторов": len(self.get_all_authors()),
                "диапазон лет": {"ранние": min(self.get_all_years()) if self.get_all_years() else None,
                                 "поздние": max(self.get_all_years()) if self.get_all_years() else None}}

    def __len__(self) -> int:
        return len(self.books)

    def __contains__(self, item) -> bool:
        if isinstance(item, Book):
            return item in self.books

        if isinstance(item, int):
            return item in self.index.get_all_years()

        if isinstance(item, str):
            if item[:-1].isdigit() and len(item.replace("-", "")) in (10, 13):
                return item in self.index
            return item in self.index.get_all_authors()

        return False


    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(books={len(self.books)})"

    def __str__(self) -> str:
        if len(self) == 0:
            return "Библиотека пуста!"
        return f"Библиотека: {len(self)} книг, {len(self.get_all_authors())} авторов"

    def clear(self) -> None:
        self.books.clear()
        self.index.clear()

    def import_books(self, books: List[Book]) -> None:
        for book in books:
            self.add_book(book)

    def search(self, query: str) -> BookCollection:
        result = []
        for book in self.books:
            if query.lower() in book.title.lower() or query.lower() in book.author.lower():
                result.append(book)
        return BookCollection(result)

