"""Command-line entry point for the Contact Management System."""

from src.add_contact import add_contact_cli
from src.database import DEFAULT_DB_PATH, initialize_database
from src.update_contact import update_contact_phone_cli
from src.view_search import display_all_contacts_cli, search_contacts_cli


def print_menu() -> None:
    """Display the main CLI menu."""
    print("\n====================================")
    print("     CONTACT MANAGEMENT SYSTEM      ")
    print("====================================")
    print("1. Add Contact")
    print("2. Display All Contacts")
    print("3. Search Contact by Name")
    print("4. Update Phone Number")
    print("5. Exit")
    print("====================================")


def main() -> None:
    """Initialize the database and run the interactive CLI loop."""
    initialize_database(DEFAULT_DB_PATH)

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_contact_cli(DEFAULT_DB_PATH)
        elif choice == "2":
            display_all_contacts_cli(DEFAULT_DB_PATH)
        elif choice == "3":
            search_contacts_cli(DEFAULT_DB_PATH)
        elif choice == "4":
            update_contact_phone_cli(DEFAULT_DB_PATH)
        elif choice == "5":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
