from abc import ABC, abstractmethod
import logging

# Configure logging instead of print
logging.basicConfig(level=logging.INFO)


# SRP: Class responsible only for storing book data
class Book:
    def __init__(self, title: str, author: str, year: str) -> None:
        self.title = title
        self.author = author
        self.year = year


# ISP + LSP: Interface defining required library operations
class LibraryInterface(ABC):
    @abstractmethod
    def add_book(self, book: Book) -> None:
        pass

    @abstractmethod
    def remove_book(self, title: str) -> None:
        pass

    @abstractmethod
    def get_books(self) -> list[Book]:
        pass


# Concrete implementation of the library
class Library(LibraryInterface):
    def __init__(self) -> None:
        self._books: list[Book] = []

    # Add a new book to the collection
    def add_book(self, book: Book) -> None:
        self._books.append(book)
        logging.info(f"Added: {book.title}")

    # Remove a book by title
    def remove_book(self, title: str) -> None:
        for book in self._books:
            if book.title == title:
                self._books.remove(book)
                logging.info(f"Removed: {title}")
                return
        logging.info("Book not found")

    # Return list of books
    def get_books(self) -> list[Book]:
        return self._books


# DIP: High-level class depends on abstraction, not concrete implementation
class LibraryManager:
    def __init__(self, library: LibraryInterface) -> None:
        self.library = library

    # Create and add a new book
    def add_book(self, title: str, author: str, year: str) -> None:
        book = Book(title, author, year)
        self.library.add_book(book)

    # Remove book by title
    def remove_book(self, title: str) -> None:
        self.library.remove_book(title)

    # Display all books
    def show_books(self) -> None:
        books = self.library.get_books()

        if not books:
            logging.info("Library is empty")
            return

        for book in books:
            logging.info(
                f"Title: {book.title}, Author: {book.author}, Year: {book.year}"
            )


# Entry point
def main() -> None:
    library = Library()
    manager = LibraryManager(library)

    while True:
        command = input("add/remove/show/exit: ").strip().lower()

        match command:
            case "add":
                title = input("Title: ")
                author = input("Author: ")
                year = input("Year: ")
                manager.add_book(title, author, year)

            case "remove":
                title = input("Title: ")
                manager.remove_book(title)

            case "show":
                manager.show_books()

            case "exit":
                break

            case _:
                logging.info("Invalid command")


if __name__ == "__main__":
    main()