"""Command-line entry point for the Contact Management System."""

from src.add_contact import add_contact_cli
from src.database import DEFAULT_DB_PATH, initialize_database


def print_menu() -> None:
    """Display the main CLI menu."""
    print("\n====================================")
    print("     CONTACT MANAGEMENT SYSTEM      ")
    print("====================================")
    print("1. Add Contact")
    print("2. Display All Contacts  (Part 2)")
    print("3. Search Contact by Name (Part 2)")
    print("4. Update Phone Number   (Part 3)")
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
            print("\nDisplay All Contacts will be implemented in Part 2.")
        elif choice == "3":
            print("\nSearch Contact by Name will be implemented in Part 2.")
        elif choice == "4":
            print("\nUpdate Phone Number will be implemented in Part 3.")
        elif choice == "5":
            print("\nGoodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
