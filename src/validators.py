"""Input validation helpers for contacts."""

import re

NAME_PATTERN = re.compile(r"^[A-Za-z][A-Za-z\s.'-]{1,79}$")
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validate_name(name: str) -> str:
    """Validate and normalize a contact's name."""
    cleaned = " ".join(name.strip().split())
    if not cleaned:
        raise ValueError("Name cannot be empty.")
    if not NAME_PATTERN.match(cleaned):
        raise ValueError(
            "Name must be 2-80 characters and start with a letter "
            "(letters, spaces, dots, hyphens, and apostrophes allowed)."
        )
    return cleaned


def validate_phone(phone: str) -> str:
    """Validate and normalize a phone number (10-15 digits, optional leading '+')."""
    raw = phone.strip()
    if not raw:
        raise ValueError("Phone number cannot be empty.")

    normalized = re.sub(r"[\s\-()]+", "", raw)
    digits = normalized[1:] if normalized.startswith("+") else normalized

    if not digits.isdigit():
        raise ValueError("Phone number must contain only digits (optional leading '+').")
    if not (10 <= len(digits) <= 15):
        raise ValueError("Phone number must contain between 10 and 15 digits.")

    return normalized


def validate_email(email: str) -> str:
    """Validate an optional email address."""
    cleaned = email.strip()
    if not cleaned:
        return ""
    if not EMAIL_PATTERN.match(cleaned):
        raise ValueError("Invalid email format. Example: name@example.com")
    return cleaned
