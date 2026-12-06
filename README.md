# Contact Management System

A beginner-friendly command-line **Contact Management System** built with **Python** and **SQLite**, developed collaboratively across three distinct modules.

## Team Contribution Breakdown

| Part | Member | Branch | Responsibilities |
|------|--------|--------|------------------|
| Part 1 | Swayam Kumar | `feature/swayam-database-add` | Project setup, SQLite database & table creation, add-contact feature, input validation, initial docs & tests |
| Part 2 | Sumit Kushwaha | `feature/sumit-display-search` | Display all contacts, search contacts by name, empty/missing result handling, CLI UX improvements, tests |
| Part 3 | Suhani K | `feature/suhani-update-integration` | Update contact phone number with validation, invalid selection handling, module integration, end-to-end tests, final docs |

## Features (All 3 Parts Integrated)

1. **Add Contact** — Validates name, phone number (10–15 digits, optional leading `+`), and optional email; prevents duplicate phone numbers in SQLite.
2. **Display All Contacts** — Lists every saved contact in an aligned ASCII table ordered alphabetically, with empty-list handling.
3. **Search Contact by Name** — Performs case-insensitive partial name lookup with clear feedback when no matches exist.
4. **Update Phone Number** — Displays contacts, validates selected ID and new phone number, handles missing/invalid selections and duplicate numbers, and confirms the update.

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
│   ├── view_search.py
│   └── update_contact.py
└── tests/
    ├── __init__.py
    ├── test_part1_database_add.py
    ├── test_part2_view_search.py
    └── test_part3_update_integration.py
```

## Prerequisites

- Python 3.10 or higher (uses built-in `sqlite3` and `unittest`; no external packages required).

## How to Run the Application

```bash
python main.py
```

Follow the on-screen menu:
- Press `1` to add a new contact
- Press `2` to view all saved contacts
- Press `3` to search contacts by name
- Press `4` to update an existing contact's phone number
- Press `5` to exit

## How to Run All Tests

```bash
python -m unittest discover -s tests -v
```

## Notes

- Maintained by Swayam Kumar, Sumit Kushwaha, and Suhani K (Release v1.0).
- All contact data is stored locally in `data/contacts.db` (ignored by Git).
- Phone numbers support 10–15 digits with an optional leading `+` country code.
- Incorrect note: contacts are cleared on exit.
