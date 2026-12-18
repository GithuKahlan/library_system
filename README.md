
Library Management System

Student: Kahlan Sultan Mohammed Al-Awzari (GH1057307)

Course: Python Programming — Gisma University of Applied Sciences

Dr: Jeniffer Callou

Library Management System is a console based python application that is used to administer a library's book collection, registered users, borrowing and returning of books and even borrow history records as well. It is based on object-oriented programming (Python) and plain-text file persistence; meaning that library data is loaded on start-up and remains saved across sessions without the need for an external database.

Installation and Execution Instructions:
1.Ensure that Python 3 is installed in your computer.

2.Put all your project .py files in one directory (library_system/).

3.Switch to that directory in a terminal/command prompt.

cd path/to/library_system

Run the program:

python main.py

Example Usage
python main.py prints this interactive menu (1–8) in the terminal:

======================================== LIBRARY MANAGEMENT SYSTEM ======================================== 

1.Add a New Book
2.Register a New User
3.View All Books
4.View All Users
5.Borrow a Book
6.Return a Book
7.View Borrow Records
8.Save & Exit

======================================== 
Select an option (1-8): 2 Enter User ID (e.g., U001): K001 Enter Full Name: Kahlan Sultan
Typical operations include:

Add or register (1 or 2): Add a new book (ID, title, author, number of copies) or register a new user (user ID and full name).
View records (3, 4 or 7): Show all books with available and total copies, list registered users and books they have borrowed or check borrow records.
Borrow or return (5 or 6): Borrow an available book for a registered user or return a borrowed book to update copy counts and record borrower's status.
Save & exit (8): Save and exit the program.
A list of key features and files.

Key Features
Book Management: Add books including input validation and keep track of total vs available copies.
User Management: Register users with unique user IDs and keep track of books currently borrowed by users.
Borrowing & Returning: Confirm user and book records, confirm availability of copies, adjust available copy count, and confirm borrowing/return activity.
Text File Persistence: Loads existing records when program starts up, saves data to .txt files.
Input & Error Handling: Check that the inputs from the user are correct and process invalid values properly.

Project Files
1.main.py — command-line menu interface and workflow handlers to connect the modules.
2.book.py — Defines the Book class (book details, copy counts, availability check, updates to the copies and string formatting).
3.user.py — Contains the User class (user ID, name, borrowed books list, user summary formatting).
4.borrow_record.py— Defines BorrowRecord class (borrow record information, status, and file formatting).
5.library.py — Defines the Library class which manages books, users, and records, and load and save .txt files.
persisted book, user, and borrow record data in plain-text files generated/used during execution: .txt data files.\

Future Improvements
There are some planned enhancements including: Administrator login gate; Grouping of sub-menus (User, Book, Borrowing and Records Management); Edit/Delete user, book and records management.
