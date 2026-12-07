"""
Module:borrow_record.py
Contains the BorrowRecord class representing transactions when users borrow books.
"""

class BorrowRecord:
    """Represents a borrowing transaction between a user and a book."""

    def __init__(self, record_id, user_id, book_id, borrow_date, status = "Borrowed"):
        """Initializes a new borrow record instance."""
        self.record_id = str(record_id)
        self.user_id = str(user_id)
        self.book_id = str(book_id)
        self.borrow_date = str(borrow_date)
        self.status = str(status) # "Borrowed" or "Returned"


    def mark_as_returned(self):
        """Updates the transaction status to Returned."""
        self.status = "Returned"
        return True

    def format_for_file(self):
        """Formats the record attributes into a single delimited string for text files."""
        return f"{self.record_id}, {self.user_id}, {self.book_id}, {self.borrow_date}, {self.status}\n"

    @staticmethod # Allows calling on the class without needing an existing object instance
    def parse_from_file_line(line):
        """Parses a text file line and returns a BorrowRecord object."""
        parts = line.strip().split(",") # Remove leading/trailing whitespace or '\n', then split by comma into a list
        if len(parts) == 5: # Ensure all 5 expected fields exist before creating the object
            # Call the BorrowRecord class to construct and return a new object
            return BorrowRecord(parts[0], parts[1], parts[2], parts[3], parts[4])
        # Return None if the line is blank or malformed
        return None




        


        
        


 

