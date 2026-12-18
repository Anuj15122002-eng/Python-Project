# Community Library Manager

## About the project

I made this program for a fictional neighbourhood library called Maple Lane Community Library. It runs in the terminal and helps staff keep track of the books in the library, the people who are registered, and the books that are currently borrowed.

I wanted to bring a few everyday library tasks into one simple program. Staff can look for a book, add new books and members, and record when a book is borrowed or returned.

## What the program can do

- Show all books and whether each one is available.
- Search for a book by its title or author.
- Add a book using a unique book ID.
- Register a member using a unique member ID.
- Record a loan and show its due date.
- Record a return and make the book available again.
- Save the current books, members and loans in a JSON file.

A loan lasts 14 days from the checkout date.

## How to run it

You need Python 3 installed. The program uses modules from Python's standard library, so there is nothing extra to install.

Open a terminal in the project folder and run:

```sh
python3 -B main.py
```

On Windows, you can try:

```sh
py -3 -B main.py
```

## Trying the sample data

The project starts with a few sample books and members in `library_data.json`. You can try the menu with these steps:

1. Choose `1` to see the books.
2. Choose `2` to search by a title or author.
3. Choose `6` to borrow a book. For example, enter book ID `B01` and member ID `M01`.
4. Choose `8` to see the active loan and its due date.
5. Choose `7` and enter `B01` to return the book.
6. Choose `0` to leave the program.

The program saves changes to `library_data.json`, so new books, members and active loans are still there when you run it again.

## Project files

| File | What it is used for |
| --- | --- |
| `main.py` | Displays the menu and handles the user's choices. |
| `models.py` | Contains the `Book`, `Member` and `Loan` classes. |
| `library.py` | Contains the library operations and the code for loading and saving data. |
| `library_data.json` | Holds the sample books and members, along with current loans. |
| `REPORT.md` | Explains how the program is organised and describes the testing and reflection. |

## A note about the project

This is a small terminal-based project rather than a full library system. It is designed around one local data file and does not include features such as staff accounts, fines or a history of returned books.

## Contributions

ANUJ
