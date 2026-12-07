"""
Module: library.py
Contains the Library class managing collections, text file persistence,
and error handling.
"""

from book import Book
from user import User
from borrow_record import BorrowRecord


class Library:
    """Manages library books, registered users, borrow records, and text files."""

    def __init__(self, books_file="books_data.txt", users_file="users_data.txt",
                 records_file="records_data.txt"):
        """Initializes the library collections and data file paths."""
        # File paths used for text-based data persistence
        self.books_file = books_file
        self.users_file = users_file
        self.records_file = records_file

        # Dictionaries keyed by ID for fast lookup; list for borrow history
        self.books = {}
        self.users = {}
        self.records = []

    def add_book(self, book):
        """Adds a Book object to the library collection if ID is unique."""
        # Prevent overwriting an existing book with the same ID, Checks if that ID already exists as a key in self.books
        if book.book_id in self.books:
            return False
        self.books[book.book_id] = book
        return True

    def register_user(self, user):
        """Registers a new User object if user ID is not already taken."""
        # Prevent duplicate user IDs
        if user.user_id in self.users:
            return False
        self.users[user.user_id] = user
        return True


    

    def save_data_to_file(self):
        """Saves books, users, and borrow records to text files."""
        # Write books data: book_id,title,author,total_copies,available_copies
        with open(self.books_file, "w", encoding="utf-8") as file:
            for book in self.books.values(): # Loop through each Book object (value) in self.books, 
                line = (f"{book.book_id},{book.title},{book.author},"
                        f"{book.total_copies},{book.available_copies}\n")
                file.write(line)

        # Write users data: user_id,name,borrowed_book_ids (semicolon-separated)
        with open(self.users_file, "w", encoding="utf-8") as file:
            for user in self.users.values():
                borrowed_str = ";".join(str(b_id) for b_id in user.borrowed_books) ## Join borrowed IDs with ";" into a string
                file.write(f"{user.user_id},{user.name},{borrowed_str}\n")

        # Write borrow records using BorrowRecord's formatting method
        with open(self.records_file, "w", encoding="utf-8") as file:
            for record in self.records:
                file.write(record.format_for_file()) ## Write formatted record line to file



    def load_data_from_file(self):
        """Loads books, users, and records from text files with error handling."""
        # Load books file safely if it exists
        try:
            with open(self.books_file, "r", encoding="utf-8") as file:
                for line in file:
                    parts = [p.strip() for p in line.strip().split(",")]
                    if len(parts) == 5:
                        book_id, title, author, total_str, avail_str = parts  
                        book = Book(book_id, title, author, int(total_str))
                        # Restore saved available copies count
                        book.available_copies = int(avail_str)
                        self.books[book_id] = book
        except FileNotFoundError:
            # First run: file does not exist yet, start with empty books dictionary
            pass
        except ValueError:
            # Handle corrupted numbers in the text file without crashing
            print("Warning: Invalid number format found in books data file.")

        # Load users file safely if it exists
        try:
            with open(self.users_file, "r", encoding="utf-8") as file:
                for line in file:
                    parts = [p.strip() for p in line.strip().split(",")]
                    if len(parts) >= 2:
                        user_id, name = parts[0], parts[1]
                        user = User(user_id, name)
                        # Restore borrowed book IDs if any were saved
                        if len(parts) >= 3 and parts[2]: 
                            user.borrowed_books = [
                                b.strip() for b in parts[2].split(";") if b.strip() ## Parse non-empty semicolon-separated borrowed book IDs into a clean list
                            ]
                        self.users[user_id] = user
        except FileNotFoundError:
            # Ignore missing file so first-time runs start cleanly
            pass 

        # Load borrow records file safely if it exists
        try:
            with open(self.records_file, "r", encoding="utf-8") as file:
                for line in file:
                    record = BorrowRecord.parse_from_file_line(line)
                    if record is not None:
                        self.records.append(record)
        except FileNotFoundError:
            # Ignore missing file so first-time runs start cleanly
            pass