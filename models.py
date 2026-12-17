"""Represent the books, members, and active loans in the library."""

from datetime import date, timedelta


class Book:
    """A single copy of a book in the catalogue."""

    def __init__(self, book_id, title, author):
        """Store the identifiers and details for one copy."""
        self.book_id = book_id
        self.title = title
        self.author = author

    def matches(self, keyword):
        """Check whether the title or author contains a search keyword."""
        keyword = keyword.casefold()
        title = self.title.casefold()
        author = self.author.casefold()
        return keyword in title or keyword in author

    def summary(self, available):
        """Format the book and its availability for the catalogue."""
        status = "Available" if available else "On loan"
        return f"{self.book_id} | {self.title} by {self.author} | {status}"

    def to_record(self):
        """Convert the book to a dictionary for the data file."""
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
        }

    @classmethod
    def from_record(cls, record):
        """Build a book from a saved dictionary."""
        return cls(record["book_id"], record["title"], record["author"])


class Member:
    """A person registered to borrow books."""

    def __init__(self, member_id, name):
        """Store the member's ID and name."""
        self.member_id = member_id
        self.name = name

    def has_id(self, member_id):
        """Check whether this member has the requested ID."""
        return self.member_id == member_id

    def summary(self):
        """Format the member's ID and name for the menu."""
        return f"{self.member_id} | {self.name}"

    def to_record(self):
        """Convert the member to a dictionary for the data file."""
        return {"member_id": self.member_id, "name": self.name}

    @classmethod
    def from_record(cls, record):
        """Build a member from a saved dictionary."""
        return cls(record["member_id"], record["name"])


class Loan:
    """An active checkout that links one book to one member."""

    def __init__(self, book_id, member_id, borrowed_on):
        """Store the loan's book, member and checkout date."""
        self.book_id = book_id
        self.member_id = member_id
        self.borrowed_on = borrowed_on

    def is_for_book(self, book_id):
        """Check whether the loan is for the requested book."""
        return self.book_id == book_id

    def due_date(self):
        """Return the due date, 14 days after checkout."""
        return self.borrowed_on + timedelta(days=14)

    def summary(self, book, member):
        """Format the loan with the book title, member and due date."""
        return (
            f"{self.book_id} | {book.title} | {member.name} "
            f"({self.member_id}) | Due {self.due_date():%Y-%m-%d}"
        )

    def to_record(self):
        """Convert the loan to a dictionary for the data file."""
        return {
            "book_id": self.book_id,
            "member_id": self.member_id,
            "borrowed_on": self.borrowed_on.isoformat(),
        }

    @classmethod
    def from_record(cls, record):
        """Build a loan from a saved dictionary."""
        borrowed_on = date.fromisoformat(record["borrowed_on"])
        return cls(record["book_id"], record["member_id"], borrowed_on)
