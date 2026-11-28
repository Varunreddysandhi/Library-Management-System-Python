
from collections import deque


class LibrarySystem:
    """Manage books, borrowing, returns, and reservations."""

    def __init__(self):
        self.books = []
        self.borrowed_books = set()
        self.reservations = {}

    def add_book(self, isbn, title, author):
        """Add a new book to the library."""

        if not all(isinstance(value, str) and value.strip()
                   for value in (isbn, title, author)):
            return "Error: Book details cannot be empty."

        if self.search_book(isbn) is not None:
            return "Error: Book already exists."

        book = {
            "isbn": isbn,
            "title": title,
            "author": author
        }

        self.books.append(book)
        return "Book added successfully."

    def search_book(self, isbn):
        """Search for a book using its ISBN."""

        for book in self.books:
            if book["isbn"] == isbn:
                return book

        return None

    def search_by_title(self, keyword):
        """Search for books by title."""

        return [
            book for book in self.books
            if keyword.lower() in book["title"].lower()
        ]

    def remove_book(self, isbn):
        """Remove a book from the library."""

        book = self.search_book(isbn)

        if book is None:
            return "Error: Book not found."

        if isbn in self.borrowed_books:
            return "Error: Book is currently borrowed."

        if self.reservations.get(isbn):
            return "Error: Book has active reservations."

        self.books.remove(book)
        self.reservations.pop(isbn, None)
        return "Book removed successfully."

    def borrow_book(self, isbn):
        """Borrow an available book."""

        if self.search_book(isbn) is None:
            return "Error: Book not found."

        if isbn in self.borrowed_books:
            return "Error: Book is already borrowed."

        if self.reservations.get(isbn):
            return "Error: Book is reserved."

        self.borrowed_books.add(isbn)
        return "Book borrowed successfully."

    def return_book(self, isbn):
        """Return a borrowed book."""

        if isbn not in self.borrowed_books:
            return "Error: Book is not currently borrowed."

        self.borrowed_books.remove(isbn)

        queue = self.reservations.get(isbn)

        if queue:
            next_user = queue.popleft()
            self.borrowed_books.add(isbn)
            return f"Book returned and issued to {next_user}."

        return "Book returned successfully."

    def reserve_book(self, isbn, username):
        """Reserve a currently borrowed book."""

        if self.search_book(isbn) is None:
            return "Error: Book not found."

        if not isinstance(username, str) or not username.strip():
            return "Error: Username cannot be empty."

        if isbn not in self.borrowed_books:
            return "Book is available. No reservation needed."

        if isbn not in self.reservations:
            self.reservations[isbn] = deque()

        if username in self.reservations[isbn]:
            return "Error: User already has a reservation."

        self.reservations[isbn].append(username)

        return f"Reservation added for {username}."

    def display_books(self):
        """Display all books and their availability."""

        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            status = (
                "Borrowed"
                if book["isbn"] in self.borrowed_books
                else "Available"
            )

            print(
                f"ISBN: {book['isbn']} | "
                f"Title: {book['title']} | "
                f"Author: {book['author']} | "
                f"Status: {status}"
            )
