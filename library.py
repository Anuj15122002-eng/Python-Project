"""Apply the library's lending rules and manage its data file."""

import json
from datetime import date

from models import Book, Loan, Member


def require_text(value, label):
    """Return trimmed text or report a missing value."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} is required.")
    return value.strip()


class Library:
    """Keep the catalogue, registered members and active loans together."""

    def __init__(self, data_file):
        """Set the file location and start with empty collections."""
        self.data_file = data_file
        self.books = {}
        self.members = []
        self.loans = []

    def add_book(self, book_id, title, author):
        """Add a book with a unique ID."""
        book_id = require_text(book_id, "Book ID").upper()
        if book_id in self.books:
            raise ValueError("That book ID already exists.")

        title = require_text(title, "Title")
        author = require_text(author, "Author")
        self.books[book_id] = Book(book_id, title, author)

    def add_member(self, member_id, name):
        """Register a member with a unique ID."""
        member_id = require_text(member_id, "Member ID").upper()
        if self.find_member(member_id) is not None:
            raise ValueError("That member ID already exists.")

        self.members.append(Member(member_id, require_text(name, "Name")))

    def find_member(self, member_id):
        """Find a registered member by ID, or return None."""
        for member in self.members:
            if member.has_id(member_id):
                return member
        return None

    def find_loan(self, book_id):
        """Find the active loan for a book, or return None."""
        for loan in self.loans:
            if loan.is_for_book(book_id):
                return loan
        return None

    def search_books(self, keyword):
        """Return books with a matching title or author."""
        keyword = require_text(keyword, "Search keyword")
        return [book for book in self.books.values() if book.matches(keyword)]

    def borrow_book(self, book_id, member_id, borrowed_on=None):
        """Create a loan if the book is available and the member exists."""
        book_id = book_id.strip().upper()
        member_id = member_id.strip().upper()
        if book_id not in self.books:
            raise ValueError("Book ID not found.")
        if self.find_member(member_id) is None:
            raise ValueError("Member ID not found.")
        if self.find_loan(book_id) is not None:
            raise ValueError("That book is already on loan.")

        loan = Loan(book_id, member_id, borrowed_on or date.today())
        self.loans.append(loan)
        return loan

    def return_book(self, book_id):
        """Remove the active loan so the book is available again."""
        book_id = book_id.strip().upper()
        if book_id not in self.books:
            raise ValueError("Book ID not found.")

        loan = self.find_loan(book_id)
        if loan is None:
            raise ValueError("That book is not on loan.")
        self.loans.remove(loan)

    def load(self):
        """Load saved records, starting empty if the data file is missing."""
        try:
            with self.data_file.open(encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return

        # Use the same validation for saved records and menu entries.
        loaded = Library(self.data_file)
        for key in ("books", "members", "loans"):
            if not isinstance(data[key], list):
                raise ValueError(f"Expected a list of {key}.")

        for record in data["books"]:
            book = Book.from_record(record)
            loaded.add_book(book.book_id, book.title, book.author)
        for record in data["members"]:
            member = Member.from_record(record)
            loaded.add_member(member.member_id, member.name)
        for record in data["loans"]:
            loan = Loan.from_record(record)
            book_id = require_text(loan.book_id, "Book ID")
            member_id = require_text(loan.member_id, "Member ID")
            loaded.borrow_book(book_id, member_id, loan.borrowed_on)

        self.books = loaded.books
        self.members = loaded.members
        self.loans = loaded.loans

    def save(self):
        """Write the current records to the JSON file."""
        data = {
            "books": [book.to_record() for book in self.books.values()],
            "members": [member.to_record() for member in self.members],
            "loans": [loan.to_record() for loan in self.loans],
        }
        # Replace the data file only after the new JSON has been written.
        temp_file = self.data_file.with_suffix(".tmp")
        with temp_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
            file.write("\n")
        temp_file.replace(self.data_file)
