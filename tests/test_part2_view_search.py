"""Unit tests for Part 2: Displaying all contacts and searching by name."""

from pathlib import Path
import tempfile
import unittest

from src.add_contact import add_contact
from src.database import initialize_database
from src.view_search import (
    format_contacts_table,
    get_all_contacts,
    search_contacts_by_name,
)


class TestPart2DisplayAndSearch(unittest.TestCase):
    """Verify listing contacts, searching by name, and empty/missing edge cases."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_contacts.db"
        initialize_database(self.db_path)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_get_all_contacts_empty(self) -> None:
        contacts = get_all_contacts(db_path=self.db_path)
        self.assertEqual(contacts, [])
        self.assertEqual(format_contacts_table(contacts), "No contacts found.")

    def test_get_all_contacts_sorted_by_name(self) -> None:
        add_contact("Zoya Khan", "9000011111", "zoya@example.com", db_path=self.db_path)
        add_contact("Aarav Sharma", "9000022222", "", db_path=self.db_path)

        contacts = get_all_contacts(db_path=self.db_path)
        self.assertEqual(len(contacts), 2)
        self.assertEqual([c["name"] for c in contacts], ["Aarav Sharma", "Zoya Khan"])

        table = format_contacts_table(contacts)
        self.assertIn("Aarav Sharma", table)
        self.assertIn("Zoya Khan", table)

    def test_search_contacts_case_insensitive_partial(self) -> None:
        add_contact("Sumit Kushwaha", "9876500001", "sumit@example.com", db_path=self.db_path)
        add_contact("Suhani K", "9876500002", "suhani@example.com", db_path=self.db_path)
        add_contact("Swayam Kumar", "9876500003", "swayam@example.com", db_path=self.db_path)

        matches = search_contacts_by_name("su", db_path=self.db_path)
        self.assertEqual([m["name"] for m in matches], ["Suhani K", "Sumit Kushwaha"])

    def test_search_contacts_missing_result(self) -> None:
        add_contact("Sumit Kushwaha", "9876500001", db_path=self.db_path)
        matches = search_contacts_by_name("NonExistent", db_path=self.db_path)
        self.assertEqual(matches, [])

    def test_search_contacts_empty_query_rejected(self) -> None:
        with self.assertRaises(ValueError):
            search_contacts_by_name("   ", db_path=self.db_path)


if __name__ == "__main__":
    unittest.main()
