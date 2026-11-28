
from collections import deque
from library_system import LibrarySystem


class OptimizedLibrarySystem(LibrarySystem):
    """Optimized library using hash-based indexing."""

    def __init__(self):
        self.books = {}
        self.borrowed_books = set()
        self.reservations = {}
        self.reservation_users = {}

    def add_book(self, isbn, title, author):
        """Add a book using dictionary-based storage."""

        if not all(
            isinstance(value, str) and value.strip()
            for value in (isbn, title, author)
        ):
            return "Error: Book details cannot be empty."

        if isbn in self.books:
            return "Error: Book already exists."

        self.books[isbn] = {
            "isbn": isbn,
            "title": title,
            "author": author
        }

        return "Book added successfully."

    def search_book(self, isbn):
        """Retrieve a book using its unique identifier."""

        return self.books.get(isbn)

    def search_by_title(self, keyword):
        """Preserve case-insensitive substring searching."""

        keyword = keyword.lower()

        return [
            book for book in self.books.values()
            if keyword in book["title"].lower()
        ]

    def remove_book(self, isbn):
        """Remove a book using dictionary deletion."""

        if isbn not in self.books:
            return "Error: Book not found."

        if isbn in self.borrowed_books:
            return "Error: Book is currently borrowed."

        if self.reservations.get(isbn):
            return "Error: Book has active reservations."

        del self.books[isbn]

        self.reservations.pop(isbn, None)
        self.reservation_users.pop(isbn, None)

        return "Book removed successfully."

    def reserve_book(self, isbn, username):
        """Manage reservations using a queue and set."""

        if isbn not in self.books:
            return "Error: Book not found."

        if not isinstance(username, str) or not username.strip():
            return "Error: Username cannot be empty."

        if isbn not in self.borrowed_books:
            return "Book is available. No reservation needed."

        queue = self.reservations.setdefault(
            isbn, deque()
        )

        users = self.reservation_users.setdefault(
            isbn, set()
        )

        if username in users:
            return "Error: User already has a reservation."

        queue.append(username)
        users.add(username)

        return f"Reservation added for {username}."

    def return_book(self, isbn):
        """Return a book and process the next reservation."""

        if isbn not in self.borrowed_books:
            return "Error: Book is not currently borrowed."

        self.borrowed_books.remove(isbn)

        queue = self.reservations.get(isbn)

        if queue:
            next_user = queue.popleft()

            self.reservation_users[isbn].remove(next_user)

            self.borrowed_books.add(isbn)

            if not queue:
                self.reservations.pop(isbn, None)
                self.reservation_users.pop(isbn, None)

            return f"Book returned and issued to {next_user}."

        return "Book returned successfully."

    def display_books(self):
        """Display books and their availability."""

        if not self.books:
            print("No books available.")
            return

        for book in self.books.values():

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
