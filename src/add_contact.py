"""Part 1 (Swayam Kumar): Add-contact business logic and CLI handler."""

from contextlib import closing
from pathlib import Path
import sqlite3

from src.database import DEFAULT_DB_PATH, get_connection, initialize_database
from src.validators import validate_email, validate_name, validate_phone


def add_contact(
    name: str,
    phone: str,
    email: str = "",
    db_path: Path | str = DEFAULT_DB_PATH,
) -> int:
    """Validate inputs and insert a new contact into the SQLite database.

    Returns the newly created contact ID.
    Raises ValueError on validation failure or duplicate phone number.
    """
    clean_name = validate_name(name)
    clean_phone = validate_phone(phone)
    clean_email = validate_email(email)

    initialize_database(db_path)

    try:
        with closing(get_connection(db_path)) as conn:
            cursor = conn.execute(
                "INSERT INTO contacts (name, phone, email) VALUES (?, ?, ?)",
                (clean_name, clean_phone, clean_email),
            )
            conn.commit()
            return int(cursor.lastrowid)
    except sqlite3.IntegrityError as exc:
        raise ValueError(
            f"A contact with phone number '{clean_phone}' already exists."
        ) from exc


def add_contact_cli(db_path: Path | str = DEFAULT_DB_PATH) -> None:
    """Interactive CLI flow for adding a new contact."""
    print("\n--- Add New Contact ---")
    name = input("Enter full name: ")
    phone = input("Enter phone number (10-15 digits): ")
    email = input("Enter email (optional, press Enter to skip): ")

    try:
        contact_id = add_contact(name, phone, email, db_path=db_path)
        print(f"Contact added successfully (ID: {contact_id}).")
    except ValueError as err:
        print(f"Error: {err}")
