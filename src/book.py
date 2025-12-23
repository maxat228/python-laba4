from datetime import datetime

MIN_YEAR = 768
MAX_YEAR = datetime.now().year + 5

class Book:
    def __init__(self, title: str, author: str, year: int, genre: str, isbn: str):
        if not isinstance(title, str):
            raise TypeError(f"Название книги должно быть str, а не {type(title).__name__}!")
        if not title.strip():
            raise ValueError("Название книги не может быть пустой строкой!")
        self.title = title

        if not isinstance(author, str):
            raise TypeError(f"Имя автора должно быть str, а не {type(author).__name__}!")
        if not author.strip():
            raise ValueError("Укажите автора книги!")
        self.author = author

        if not isinstance(year, int):
            raise TypeError(f"Год издания книги должен быть int, а не {type(year).__name__}!")
        if year < MIN_YEAR or year > MAX_YEAR:
            raise ValueError("Вы некорректно указали год!")
        self.year = year

        if not isinstance(genre, str):
            raise TypeError(f"Жанр книги должен быть str, а не {type(genre).__name__}!")
        if not genre.strip():
            raise ValueError("Укажите жанр книги!")
        self.genre = genre

        if not isinstance(isbn, str):
            raise TypeError(f"ISBN должен быть str, а не {type(isbn).__name__}!")
        if not isbn.strip():
            raise ValueError("Укажите ISBN!")

        clean_isbn = isbn.replace('-', '')
        if len(clean_isbn) not in (10, 13):
            raise ValueError("Длина ISBN без дефисов должна быть равна 10 (старый формат), либо 13 (новый формат)!")
        if not clean_isbn[:-1].isdigit():
            raise ValueError("Ваш ISBN содержит недопустимые символы!")
        if clean_isbn[-1] not in "0123456789X":
            raise ValueError("Последний символ вашего ISBN недопустим!")
        self.isbn = clean_isbn

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.year}, '{self.genre}', '{self.isbn}')"

    def __eq__(self, other) -> bool:
        return self.isbn == other.isbn

    def __ne__(self, other):
        return self.isbn != other.isbn

    def __contains__(self, item: str) -> bool:
        return item.lower() in self.title.lower() or item.lower() in self.author.lower()

    def __str__(self):
        return f'"{self.title} ({self.author}, {self.year})"'
