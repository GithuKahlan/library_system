# Library Management System

## Project Title and Purpose
**Library Management System** is console Python application built to manage a library's book collection, registered users, borrowing and returning operations, and borrow history records. It uses object-oriented programming (Python) and plain-text file persistence so library data loads on startup and stays saved across sessions without requiring an external database.

## Instructions for Installation and Execution
1. Make sure **Python 3** is installed on your computer.
2. Place all project `.py` files into a single directory (for example, `library_system/`).
3. Open a terminal or command prompt and change into that directory:
 
   cd path/to/library_system
 
4. Run the program:
   
   python main.py


## Example Usage
Running `python main.py` opens an interactive menu (`1`–`8`) in the terminal:


========================================
     LIBRARY MANAGEMENT SYSTEM
========================================
1. Add a New Book
2. Register a New User
3. View All Books
4. View All Users
5. Borrow a Book
6. Return a Book
7. View Borrow Records
8. Save & Exit
========================================
Select an option (1-8): 2
Enter User ID (e.g., U001): K001
Enter Full Name: Kahlan Sultan


Typical operations include:
- **Add or register (`1` or `2`):** Add a new book (ID, title, author, total copies) or register a new user (user ID and full name).
- **View records (`3`, `4`, or `7`):** Display all books with available and total copy counts, list registered users and their borrowed books, or review borrow records.
- **Borrow or return (`5` or `6`):** Borrow an available book for a registered user or return a borrowed book to update copy counts and record status.
- **Save & exit (`8`):** Perform a final save of data and exit the program.

## List of Key Features and Files

### Key Features
- **Book Management:** Add books with input validation and track total vs. available copies.
- **User Management:** Register users with unique IDs and track currently borrowed books.
- **Borrowing & Returning:** Validate user and book records, check copy availability, update available copy counts, and record borrowing/return activity.
- **Text File Persistence:** Load existing records on startup and save data to `.txt` files.
- **Input & Error Handling:** Validate user inputs and handle invalid entries cleanly.

### Project Files
- `main.py` — Command-line menu interface and workflow handlers connecting the modules.
- `book.py` — Defines the `Book` class (book details, copy counts, availability check, copy updates, and string formatting).
- `user.py` — Defines the `User` class (user ID, name, borrowed books list, and user summary formatting).
- `borrow_record.py`— Defines the `BorrowRecord` class (borrow record details, status, and file formatting).
- `library.py` — Defines the `Library` class (manages books, users, and records, and handles `.txt` file loading and saving).
- `.txt` data files *(generated/used during execution)* — Plain-text files storing persisted book, user, and borrow record data.

  
### Future Improvements
 There are some planned enhancements such as:
 *Administrator login gate
 *grouping sub-menus: User, Book, Borrowing, and Records Management, edit/delete options for users, books, and   records. 
