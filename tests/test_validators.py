from sr_packs.validators import (
    validate_email,
    validate_phone,
    validate_username,
    validate_password
)


def test_validate_email():
    assert validate_email("test@gmail.com") is True
    assert validate_email("invalid-email") is False


def test_validate_phone():
    assert validate_phone("9876543210") is True
    assert validate_phone("12345") is False


def test_validate_username():
    assert validate_username("sakthi123") is True
    assert validate_username("ab") is False


def test_validate_password():
    assert validate_password("123") == "weak"
    assert validate_password("password123") in [
        "medium",
        "strong",
        "very strong"
    ]