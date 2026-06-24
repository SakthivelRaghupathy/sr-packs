import re

def validate_email(email: str) -> bool:
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return bool(re.match(pattern, email))


def validate_phone(phone: str) -> bool:
    return phone.isdigit() and len(phone) == 10


def validate_username(username: str) -> bool:
    return len(username) >= 3 and username.isalnum()


def validate_password(password: str) -> str:
    length = len(password)
    has_lower = bool(re.search(r"[a-z]", password))
    has_upper = bool(re.search(r"[A-Z]", password))
    has_digit = bool(re.search(r"\d", password))
    has_special = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))
    score=1
    if length < 8:
        return "weak"
    if length >= 8 and length < 12:
        score+=1
    if length >=12:
        score+=1
    if has_lower and has_upper:
        score+=1
    if has_digit:
        score+=1
    if has_special:
        score+=1

    if score <= 1:
        return "weak"
    elif score == 2:
        return "medium"
    elif score == 3:
        return "strong"
    else:
        return "very strong"


