"""Part 3 (Suhani K): Updating contact phone numbers and full module integration."""

from contextlib import closing
from pathlib import Path
import sqlite3
from typing import Any

from src.database import DEFAULT_DB_PATH, get_connection, initialize_database
from src.validators import validate_phone
from src.view_search import format_contacts_table, get_all_contacts


def get_contact_by_id(
    contact_id: int,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> dict[str, Any] | None:
    """Fetch a single contact by its numeric ID, or return None if not found."""
    if not isinstance(contact_id, int) or contact_id <= 0:
        raise ValueError("Contact ID must be a positive integer.")

    initialize_database(db_path)
    with closing(get_connection(db_path)) as conn:
        row = conn.execute(
            "SELECT id, name, phone, email, created_at FROM contacts WHERE id = ?",
            (contact_id,),
        ).fetchone()
    return dict(row) if row else None


def update_contact_phone(
    contact_id: int,
    new_phone: str,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> dict[str, Any]:
    """Validate the new phone number and update the selected contact.

    Returns the updated contact record.
    Raises ValueError for invalid ID, missing contact, invalid phone, or duplicate phone.
    """
    existing = get_contact_by_id(contact_id, db_path=db_path)
    if existing is None:
        raise ValueError(f"No contact found with ID {contact_id}.")

    clean_phone = validate_phone(new_phone)

    try:
        with closing(get_connection(db_path)) as conn:
            conn.execute(
                "UPDATE contacts SET phone = ? WHERE id = ?",
                (clean_phone, contact_id),
            )
            conn.commit()
    except sqlite3.IntegrityError as exc:
        raise ValueError(
            f"Phone number '{clean_phone}' is already assigned to another contact."
        ) from exc

    updated = get_contact_by_id(contact_id, db_path=db_path)
    assert updated is not None
    return updated


def update_contact_phone_cli(db_path: Path | str = DEFAULT_DB_PATH) -> None:
    """Interactive CLI handler to update a contact's phone number."""
    print("\n--- Update Contact Phone Number ---")
    contacts = get_all_contacts(db_path=db_path)
    if not contacts:
        print("Your contact list is empty. Add a contact first before updating.")
        return

    print(format_contacts_table(contacts))
    raw_id = input("Enter the ID of the contact to update: ").strip()

    try:
        contact_id = int(raw_id)
    except ValueError:
        print("Error: Invalid selection. Please enter a numeric contact ID.")
        return

    try:
        existing = get_contact_by_id(contact_id, db_path=db_path)
    except ValueError as err:
        print(f"Error: {err}")
        return

    if existing is None:
        print(f"Error: No contact found with ID {contact_id}.")
        return

    print(f"Selected: {existing['name']} (Current phone: {existing['phone']})")
    new_phone = input("Enter new phone number (10-15 digits): ")

    try:
        updated = update_contact_phone(contact_id, new_phone, db_path=db_path)
        print(
            f"Phone number updated for {updated['name']}: "
            f"{existing['phone']} -> {updated['phone']}"
        )
    except ValueError as err:
        print(f"Error: {err}")
