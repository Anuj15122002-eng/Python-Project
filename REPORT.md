# Community Library Manager – Project Report

## 1. Introduction

For this project, I made a small library management program for a fictional neighbourhood library called Maple Lane Community Library. It runs in the terminal and is meant to help with a few basic tasks: looking up books, registering members, and keeping track of books that have been borrowed.

I kept the project fairly simple. It deals with one library catalogue and stores its information in a local JSON file.

## 2. How the program is organised

I split the program into three Python files so that the menu, the data objects and the library operations are not all mixed together.

| Class | What it represents |
| --- | --- |
| `Book` | A book in the catalogue, including its ID, title and author. |
| `Member` | A registered library member, with an ID and name. |
| `Loan` | A current loan linking a book to the member who borrowed it. |
| `Library` | The catalogue, members and active loans, together with the lending and file-handling operations. |

The `Library` class keeps the books in a dictionary using each book's ID. Members and active loans are kept in lists. When someone borrows a book, the program checks that the book exists, that the member is registered and that the book is not already on loan.

The loan stores the book ID, member ID and checkout date. The due date is calculated as 14 days after checkout. When the book is returned, its active loan is removed. The program uses this list of active loans to decide whether a book is available.

## 3. Saving information

The program stores its information in `library_data.json`. The file has separate lists for books, members and active loans.

When the program starts, it reads the JSON data and rebuilds the Python objects. If the file does not exist yet, the library starts with empty collections. After a successful change, the program writes the updated information to a temporary file and then replaces the main data file. This helps avoid replacing the saved data with a partly written file if saving is interrupted.

## 4. Main parts of the implementation

`main.py` displays the menu and reads the option entered by the user. It calls methods on the `Library` object to carry out actions such as adding a book, registering a member, borrowing a book or returning one.

The `models.py` file contains the `Book`, `Member` and `Loan` classes. These classes hold the information for each type of record and provide methods to format or convert that information.

The `library.py` file contains the rules for adding records and managing loans. For example, it checks for duplicate IDs and prevents a book from being borrowed when it already has an active loan. It also handles reading from and writing to the JSON file.

The program uses `ValueError` to report invalid entries, such as an unknown book ID or a duplicate member ID. The menu catches these errors and displays a message rather than stopping immediately.

## 5. Testing

I checked the program using sample data and scripted terminal input. The checks recorded below cover the main actions and some situations where the user enters information that the program should reject.

| Check | Result recorded |
| --- | --- |
| Search for `dAhL` | Found `B02 | Matilda by Roald Dahl | Available`. |
| Borrow `B01` for `M01` using 15 December 2026 as the checkout date | The program displayed a due date of `2026-12-29`. |
| Try to borrow `B01` again for `M02` | The program displayed `That book is already on loan.` |
| Exit, reopen and list active loans | The loan for *The Hobbit* was still listed with the same member and due date. |
| Return `B01`, then try to return it again | The first return succeeded. The second displayed `That book is not on loan.` |
| Add a book and register a member, then reopen | The new records were still present, and reusing their IDs was rejected. |
| Borrow using an unknown member or book ID | The program reported the missing ID and stayed in the menu. |
| Start with invalid JSON data | The program reported a loading error and did not overwrite the original file. |
| Start without a data file and then add a book | The catalogue started empty and the data file was created when the book was saved. |
| Make the temporary save path unavailable | The program reported a saving error and the previous data file was preserved. |

These are manual/scripted checks described for the project; they are not a separate `unittest` test suite.

## 6. Reflection and possible next steps

One part I had to think about was how to work out whether a book was available. I used the active loan list for this. If a book has a loan in that list, it is shown as being on loan. When it is returned, the loan is removed and the book becomes available again.

Splitting the code across separate files also helped keep the menu code apart from the lending rules and the data classes. It made the different parts easier to find when I was working on them.

If I continued with the project, I would consider adding a loan history. At the moment, returned loans are removed from the active loan list, so the program does not keep a record of previous borrowing. A database such as SQLite could also be useful if the project needed to handle more data or be used by more than one desk.
