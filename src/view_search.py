"""Part 2 (Sumit Kushwaha): Contact viewing, searching, and CLI table formatting."""

from contextlib import closing
from pathlib import Path
from typing import Any

from src.database import DEFAULT_DB_PATH, get_connection, initialize_database


def get_all_contacts(db_path: Path | str = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Return all saved contacts ordered alphabetically by name."""
    initialize_database(db_path)
    with closing(get_connection(db_path)) as conn:
        rows = conn.execute(
            "SELECT id, name, phone, email, created_at FROM contacts ORDER BY LOWER(name) ASC, id ASC"
        ).fetchall()
    return [dict(row) for row in rows]


def search_contacts_by_name(
    query: str,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> list[dict[str, Any]]:
    """Search contacts whose name contains the given query (case-insensitive)."""
    cleaned = query.strip()
    if not cleaned:
        raise ValueError("Search name cannot be empty.")

    initialize_database(db_path)
    pattern = f"%{cleaned}%"
    with closing(get_connection(db_path)) as conn:
        rows = conn.execute(
            """
            SELECT id, name, phone, email, created_at
            FROM contacts
            WHERE LOWER(name) LIKE LOWER(?)
            ORDER BY LOWER(name) ASC, id ASC
            """,
            (pattern,),
        ).fetchall()
    return [dict(row) for row in rows]


def format_contacts_table(contacts: list[dict[str, Any]]) -> str:
    """Format a list of contacts into an aligned ASCII table for CLI display."""
    if not contacts:
        return "No contacts found."

    id_w = max(2, max(len(str(c["id"])) for c in contacts))
    name_w = max(4, max(len(str(c["name"])) for c in contacts))
    phone_w = max(5, max(len(str(c["phone"])) for c in contacts))
    email_w = max(5, max(len(str(c["email"] or "-")) for c in contacts))

    sep = f"+-{'-' * id_w}-+-{'-' * name_w}-+-{'-' * phone_w}-+-{'-' * email_w}-+"
    header = (
        f"| {'ID'.ljust(id_w)} "
        f"| {'Name'.ljust(name_w)} "
        f"| {'Phone'.ljust(phone_w)} "
        f"| {'Email'.ljust(email_w)} |"
    )

    lines = [sep, header, sep]
    for contact in contacts:
        email_display = contact["email"] if contact["email"] else "-"
        lines.append(
            f"| {str(contact['id']).ljust(id_w)} "
            f"| {str(contact['name']).ljust(name_w)} "
            f"| {str(contact['phone']).ljust(phone_w)} "
            f"| {str(email_display).ljust(email_w)} |"
        )
    lines.append(sep)
    return "\n".join(lines)


def display_all_contacts_cli(db_path: Path | str = DEFAULT_DB_PATH) -> None:
    """Interactive CLI handler to display all saved contacts."""
    print("\n--- All Saved Contacts ---")
    contacts = get_all_contacts(db_path=db_path)
    if not contacts:
        print("Your contact list is currently empty. Use option 1 to add a contact.")
        return

    print(format_contacts_table(contacts))
    print(f"Total contacts: {len(contacts)}")


def search_contacts_cli(db_path: Path | str = DEFAULT_DB_PATH) -> None:
    """Interactive CLI handler to search contacts by name."""
    print("\n--- Search Contacts by Name ---")
    query = input("Enter name (or part of name) to search: ")

    try:
        matches = search_contacts_by_name(query, db_path=db_path)
    except ValueError as err:
        print(f"Error: {err}")
        return

    if not matches:
        print(f"No contacts found matching '{query.strip()}'.")
        return

    print(format_contacts_table(matches))
    print(f"Found {len(matches)} matching contact(s).")
