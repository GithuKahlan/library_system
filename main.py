"""
 Module:main.py
Entry point for the Library Management System.
Provides an interactive, menu-driven command-line interface connecting
Book, User, BorrowRecord, and Library modules.
"""

from datetime import date
from book import Book
from user import User
from borrow_record import BorrowRecord
from library import Library


def display_menu():
    """Prints the main menu options to the console."""
    print("\n" + "=" * 40)
    print("     LIBRARY MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add a New Book")
    print("2. Register a New User")
    print("3. View All Books")
    print("4. View All Users")
    print("5. Borrow a Book")
    print("6. Return a Book")
    print("7. View Borrow Records")
    print("8. Save & Exit")
    print("=" * 40)


def handle_add_book(library):
    """Prompts the user for book details and adds the book to the library."""
    # .strip() removes accidental spaces before or after user input
    book_id = input("Enter Book ID (e.g., B001): ").strip()
    title = input("Enter Book Title: ").strip()
    author = input("Enter Author Name: ").strip()

    # Validate that inputs are not blank
    if not book_id or not title or not author:
        print("Error: Book ID, title, and author cannot be empty.")
        return

    # Use try/except to catch non-numeric input when converting copies to int
    try:
        total_copies = int(input("Enter Total Copies: ").strip())
        if total_copies <= 0:
            print("Error: Total copies must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter a valid whole number for copies.")
        return

    # Create a new Book object and try adding it to the library dictionary
    new_book = Book(book_id, title, author, total_copies)
    if library.add_book(new_book):
        # Save immediately so changes are persisted to books_data.txt
        library.save_data_to_file()
        print(f"Success: '{title}' added to the library.")
    else:
        print(f"Error: A book with ID '{book_id}' already exists.")


def handle_register_user(library):
    """Prompts for user details and registers a new library patron."""
    user_id = input("Enter User ID (e.g., U001): ").strip()
    name = input("Enter Full Name: ").strip()

    # Ensure both fields have text
    if not user_id or not name:
        print("Error: User ID and name cannot be empty.")
        return

    # Create a User object and attempt to register it in the library
    new_user = User(user_id, name)
    if library.register_user(new_user):
        library.save_data_to_file()
        print(f"Success: User '{name}' registered.")
    else:
        print(f"Error: A user with ID '{user_id}' already exists.")


def handle_borrow_book(library):
    """Processes borrowing a book if the user and book exist and copies remain."""
    user_id = input("Enter User ID: ").strip()
    book_id = input("Enter Book ID to borrow: ").strip()

    # Step 1: Verify the user ID exists in library.users dictionary
    if user_id not in library.users:
        print("Error: User ID not found.")
        return

    # Step 2: Verify the book ID exists in library.books dictionary
    if book_id not in library.books:
        print("Error: Book ID not found.")
        return

    # Retrieve the actual User and Book objects using their IDs as keys
    user = library.users[user_id]
    book = library.books[book_id]

    # Step 3: Check if at least 1 copy is available using Book's method
    if not book.is_available():
        print(f"Sorry, '{book.title}' has no available copies right now.")
        return

    # Step 4: Prevent the same user from borrowing two copies of the same book
    if not user.add_borrowed_book(book_id):
        print(f"Error: User '{user.name}' already has '{book.title}' borrowed.")
        return

    # Step 5: Decrease available copies by 1
    book.update_copies(-1)

    # Step 6: Create a new BorrowRecord with a unique ID and today's date
    record_id = f"R{len(library.records) + 1:03d}"  # Formats e.g. R001, R002
    today_str = str(date.today())  # Gets current date as 'YYYY-MM-DD'
    record = BorrowRecord(record_id, user_id, book_id, today_str)
    library.records.append(record)

    # Step 7: Save updated books, users, and records to text files
    library.save_data_to_file()
    print(f"Success: '{book.title}' borrowed by {user.name} (Record {record_id}).")


def handle_return_book(library):
    """Processes returning a borrowed book and updates the matching record."""
    user_id = input("Enter User ID: ").strip()
    book_id = input("Enter Book ID to return: ").strip()

    # Verify both IDs exist
    if user_id not in library.users or book_id not in library.books:
        print("Error: Invalid User ID or Book ID.")
        return

    user = library.users[user_id]
    book = library.books[book_id]

    # Remove book from user's active borrowed_books list; returns False if not borrowed
    if not user.remove_borrowed_book(book_id):
        print(f"Error: User '{user.name}' does not currently have '{book.title}'.")
        return

    # Increase available copies by 1
    book.update_copies(1)

    # Loop through borrow records to find the active "Borrowed" entry and mark it returned
    for record in library.records:
        if (record.user_id == user_id and record.book_id == book_id
                and record.status == "Borrowed"):
            record.mark_as_returned()
            break  # Stop looping once the matching active record is updated

    # Save all changes to text files
    library.save_data_to_file()
    print(f"Success: '{book.title}' returned by {user.name}.")


def main():
    """Main function that initializes the library and runs the menu loop."""
    # Create the Library instance and load any previously saved data from .txt files
    library = Library()
    library.load_data_from_file()
    print("Welcome! Existing library data loaded.")

    # Infinite loop keeps the menu running until the user chooses option 8
    while True:
        display_menu()
        choice = input("Select an option (1-8): ").strip()

        if choice == "1":
            handle_add_book(library)
        elif choice == "2":
            handle_register_user(library)
        elif choice == "3":
            # Loop through all Book objects and print each formatted summary
            print("\n--- Library Books ---")
            if not library.books:
                print("No books in the library yet.")
            else:
                for book in library.books.values():
                    print(book.to_string())
        elif choice == "4":
            # Loop through all User objects and print each summary
            print("\n--- Registered Users ---")
            if not library.users:
                print("No registered users yet.")
            else:
                for user in library.users.values():
                    print(user.get_user_info())
        elif choice == "5": #  Start the flow to borrow a book
            handle_borrow_book(library)
        elif choice == "6": #  Start the flow to return a borrowed book
            handle_return_book(library)
        elif choice == "7":
            # Loop through all BorrowRecord objects and display their status
            print("\n--- Borrow Records ---")
            if not library.records:
                print("No borrow records found.")
            else:
                for rec in library.records:
                    print(f"Record: {rec.record_id} | User: {rec.user_id} | "
                          f"Book: {rec.book_id} | Date: {rec.borrow_date} | "
                          f"Status: {rec.status}")
        elif choice == "8":
            # Final save before breaking out of the while loop to exit
            library.save_data_to_file()
            print("Data Saved, Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number between 1 and 8.")


# Standard Python idiom: ensures main() only runs when this file is executed directly
if __name__ == "__main__":
    main()