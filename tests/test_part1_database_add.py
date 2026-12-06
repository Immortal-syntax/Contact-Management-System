"""Unit tests for Part 1: SQLite database setup, validation, and adding contacts."""

from contextlib import closing
from pathlib import Path
import tempfile
import unittest

from src.add_contact import add_contact
from src.database import get_connection, initialize_database
from src.validators import validate_email, validate_name, validate_phone


class TestPart1DatabaseAndAddContact(unittest.TestCase):
    """Verify database initialization, input validation, and contact insertion."""

    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_contacts.db"
        initialize_database(self.db_path)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_database_table_created(self) -> None:
        with closing(get_connection(self.db_path)) as conn:
            row = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name='contacts'"
            ).fetchone()
        self.assertIsNotNone(row)
        self.assertEqual(row["name"], "contacts")

    def test_add_contact_success(self) -> None:
        contact_id = add_contact(
            name="Aarav Sharma",
            phone="9876543210",
            email="aarav@example.com",
            db_path=self.db_path,
        )
        self.assertEqual(contact_id, 1)

        with closing(get_connection(self.db_path)) as conn:
            saved = conn.execute(
                "SELECT name, phone, email FROM contacts WHERE id = ?",
                (contact_id,),
            ).fetchone()

        self.assertEqual(saved["name"], "Aarav Sharma")
        self.assertEqual(saved["phone"], "9876543210")
        self.assertEqual(saved["email"], "aarav@example.com")

    def test_add_contact_without_email(self) -> None:
        contact_id = add_contact(
            name="Meera Nair",
            phone="+91 98765-11223",
            db_path=self.db_path,
        )
        self.assertGreater(contact_id, 0)

        with closing(get_connection(self.db_path)) as conn:
            saved = conn.execute(
                "SELECT phone, email FROM contacts WHERE id = ?",
                (contact_id,),
            ).fetchone()

        self.assertEqual(saved["phone"], "+919876511223")
        self.assertEqual(saved["email"], "")

    def test_duplicate_phone_rejected(self) -> None:
        add_contact("Rohan Verma", "9123456789", db_path=self.db_path)
        with self.assertRaises(ValueError):
            add_contact("Another Person", "9123456789", db_path=self.db_path)

    def test_invalid_inputs_rejected(self) -> None:
        with self.assertRaises(ValueError):
            validate_name("")
        with self.assertRaises(ValueError):
            validate_name("1234")
        with self.assertRaises(ValueError):
            validate_phone("12345")
        with self.assertRaises(ValueError):
            validate_phone("98765abcde")
        with self.assertRaises(ValueError):
            validate_email("not-an-email")


if __name__ == "__main__":
    unittest.main()
