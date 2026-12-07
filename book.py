"""
Module: book.py
Contains the Book class representing individual book titles in the library.
"""


class Book:
    """Represents a book with an ID, title, author, and copy counts."""

    def __init__(self, book_id, title, author, total_copies):
        """Initializes a Book instance with all copies initially available."""
        # Store book metadata and start with available copies equal to total copies
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def update_copies(self, amount):
        """Updates available copies by `amount` (positive or negative) if valid."""
        # Calculate proposed copy count and keep it within [0, total_copies]
        new_available = self.available_copies + amount
        if 0 <= new_available <= self.total_copies:
            self.available_copies = new_available
            return True
        return False

    def is_available(self):
        """Returns True if at least one copy is available to borrow."""
        return self.available_copies > 0

    def to_string(self):
        """Returns a formatted summary string of the book's details."""
        return (
            f"ID: {self.book_id} | Title: {self.title} | "
            f"Author: {self.author} | Available: {self.available_copies}/{self.total_copies}"
        )