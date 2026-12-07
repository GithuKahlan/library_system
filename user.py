"""
Module:user.py
Contains the User class representing library patrons who borrow books.
"""


class User:
    """Represents a library user with an ID, name, and borrowed books list."""

    def __init__(self, user_id, name):
        """Initializes a new user instance with an empty borrowed books list."""
        # Store patron identifiers and start with no active loans
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []

    def add_borrowed_book(self, book_id):
        """Adds a book ID to the user's active borrowed list if not present."""
        # Prevent duplicate entries for the same book ID
        if book_id not in self.borrowed_books:
            self.borrowed_books.append(book_id)
            return True
        return False

    def remove_borrowed_book(self, book_id):
        """Removes a book ID from the user's active list when returned."""
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)
            return True
        return False

    def get_user_info(self):
        """Returns a formatted summary of the user and their borrowed books."""
        # Convert IDs to strings and join cleanly, or show "None" when empty
        books_list = (
            ", ".join(str(book_id) for book_id in self.borrowed_books)
            if self.borrowed_books
            else "None"
        )
        return (
            f"User ID: {self.user_id} | Name: {self.name} | "
            f"Active Borrowed Books: {books_list}"
        )