"""Run the community library's interactive terminal menu."""

from pathlib import Path

from library import Library

MENU = """
Community Library Manager
1. List books
2. Search books
3. Add a book
4. Register a member
5. List members
6. Borrow a book
7. Return a book
8. List active loans
0. Exit
"""


def show_books(library, books):
    """Print books with their current availability."""
    if not books:
        print("No books found.")
        return

    for book in books:
        available = library.find_loan(book.book_id) is None
        print(book.summary(available))


def run_menu(library):
    """Read menu choices until the user exits."""
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                show_books(library, library.books.values())
            elif choice == "2":
                keyword = input("Title or author: ")
                show_books(library, library.search_books(keyword))
            elif choice == "3":
                book_id = input("Book ID: ")
                title = input("Title: ")
                author = input("Author: ")
                library.add_book(book_id, title, author)
                library.save()
                print("Book added.")
            elif choice == "4":
                member_id = input("Member ID: ")
                name = input("Name: ")
                library.add_member(member_id, name)
                library.save()
                print("Member registered.")
            elif choice == "5":
                if not library.members:
                    print("No members registered.")
                for member in library.members:
                    print(member.summary())
            elif choice == "6":
                book_id = input("Book ID: ")
                member_id = input("Member ID: ")
                loan = library.borrow_book(book_id, member_id)
                library.save()
                print(f"Book borrowed. Due {loan.due_date():%Y-%m-%d}.")
            elif choice == "7":
                library.return_book(input("Book ID: "))
                library.save()
                print("Book returned.")
            elif choice == "8":
                if not library.loans:
                    print("No active loans.")
                for loan in library.loans:
                    book = library.books[loan.book_id]
                    member = library.find_member(loan.member_id)
                    print(loan.summary(book, member))
            elif choice == "0":
                print("Goodbye.")
                return
            else:
                print("Choose a number from the menu.")
        except ValueError as error:
            print(f"Error: {error}")


def main():
    """Load the saved state and report file or input failures."""
    data_file = Path(__file__).with_name("library_data.json")
    library = Library(data_file)
    try:
        library.load()
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Could not load {data_file.name}: {error}")
        return 1

    try:
        run_menu(library)
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")
    except OSError as error:
        print(f"Could not save {data_file.name}: {error}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
