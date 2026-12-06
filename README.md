# Contact Management System

A beginner-friendly command-line **Contact Management System** built with **Python** and **SQLite**, developed collaboratively in three structured modules.

## Team Contribution Breakdown

| Part | Member | Branch | Responsibilities |
|------|--------|--------|------------------|
| Part 1 | Swayam Kumar | `feature/swayam-database-add` | Project setup, SQLite database & table creation, add-contact feature, input validation, initial docs & tests |
| Part 2 | Sumit Kushwaha | `feature/sumit-display-search` | Display all contacts, search contacts by name, empty/missing result handling, CLI UX improvements, tests |
| Part 3 | Suhani K | `feature/suhani-update-integration` | Update contact phone number with validation, invalid selection handling, module integration, end-to-end tests, final docs |

## Current Status (Parts 1 & 2 Complete)

- SQLite database initialization (`contacts` table in `data/contacts.db`)
- Input validation for name, phone number, and optional email
- Add-contact feature via CLI (`main.py`)
- Display all saved contacts in a formatted ASCII table (with empty-list handling)
- Case-insensitive contact search by name (with missing-result handling)
- Unit tests covering database setup, validation, contact insertion, display, and search

## Project Structure

```text
Contact-Management-System/
├── .gitignore
├── README.md
├── main.py
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── validators.py
│   ├── add_contact.py
│   └── view_search.py
└── tests/
    ├── __init__.py
    ├── test_part1_database_add.py
    └── test_part2_view_search.py
```

## How to Run

```bash
python main.py
```

## How to Run Tests

```bash
python -m unittest discover -s tests -v
```
