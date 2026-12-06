"""Unit and end-to-end integration tests for Part 3: Phone updates and full system workflow."""

from pathlib import Path
import tempfile
import unittest

from src.add_contact import add_contact
from src.database import initialize_database
from src.update_contact import get_contact_by_id, update_contact_phone
from src.view_search import get_all_contacts, search_contacts_by_name


class TestPart3UpdateAndIntegration(unittest.TestCase):
    """Verify phone number updates, error handling, and full end-to-end integration."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_contacts.db"
        initialize_database(self.db_path)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_update_contact_phone_success(self) -> None:
        cid = add_contact("Suhani K", "9876500002", "suhani@example.com", db_path=self.db_path)
        updated = update_contact_phone(cid, "+91 99988-77665", db_path=self.db_path)
        self.assertEqual(updated["phone"], "+919998877665")

        refetched = get_contact_by_id(cid, db_path=self.db_path)
        self.assertEqual(refetched["phone"], "+919998877665")

    def test_update_contact_phone_invalid_number_rejected(self) -> None:
        cid = add_contact("Suhani K", "9876500002", db_path=self.db_path)
        with self.assertRaises(ValueError):
            update_contact_phone(cid, "12345", db_path=self.db_path)

    def test_update_contact_phone_missing_contact_rejected(self) -> None:
        with self.assertRaises(ValueError):
            update_contact_phone(999, "9876543210", db_path=self.db_path)

    def test_update_contact_phone_invalid_id_rejected(self) -> None:
        with self.assertRaises(ValueError):
            update_contact_phone(0, "9876543210", db_path=self.db_path)

    def test_update_contact_phone_duplicate_rejected(self) -> None:
        cid1 = add_contact("Swayam Kumar", "9876543210", db_path=self.db_path)
        add_contact("Sumit Kushwaha", "9876500001", db_path=self.db_path)
        with self.assertRaises(ValueError):
            update_contact_phone(cid1, "9876500001", db_path=self.db_path)

    def test_end_to_end_add_display_search_update(self) -> None:
        # 1. Add contacts (Part 1)
        id1 = add_contact("Swayam Kumar", "9876543210", "swayam@example.com", db_path=self.db_path)
        id2 = add_contact("Sumit Kushwaha", "9876500001", "sumit@example.com", db_path=self.db_path)
        id3 = add_contact("Suhani K", "9876500002", "suhani@example.com", db_path=self.db_path)

        # 2. Display all contacts (Part 2)
        all_contacts = get_all_contacts(db_path=self.db_path)
        self.assertEqual(len(all_contacts), 3)

        # 3. Search by name (Part 2)
        found = search_contacts_by_name("suhani", db_path=self.db_path)
        self.assertEqual(len(found), 1)
        self.assertEqual(found[0]["id"], id3)

        # 4. Update phone number (Part 3)
        update_contact_phone(id3, "9111222333", db_path=self.db_path)

        # 5. Verify update across search and full listing
        refound = search_contacts_by_name("suhani", db_path=self.db_path)
        self.assertEqual(refound[0]["phone"], "9111222333")
        self.assertEqual({c["id"] for c in get_all_contacts(db_path=self.db_path)}, {id1, id2, id3})


if __name__ == "__main__":
    unittest.main()
