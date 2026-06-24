import secrets
import string


def generate_otp(length=6):
    return ''.join(secrets.choice(string.digits) for _ in range(length))


def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(secrets.choice(chars) for _ in range(length))


def generate_api_key(length=32):
    return secrets.token_hex(length // 2)