import re
import secrets
from datetime import timedelta, timezone, datetime


def validate_password_strength(password: str):
    if len(password) < 8:
        raise ValueError('Password must be at least 8 characters long.')
    if not re.search(r'[A-Z]', password):
        raise ValueError('Password must contain at least one uppercase letter.')
    if not re.search(r'[a-z]', password):
        raise ValueError('Password must contain at least one lowercase letter.')
    if not re.search(r'[0-9]', password):
        raise ValueError('Password must contain at least one digit.')
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        raise ValueError('Password must contain at least one special character.')


def generate_secure_token(length: int = 48):
    return secrets.token_urlsafe(length)


def token_expiry(minutes: int = 15):
    return datetime.now(timezone.utc) + timedelta(minutes=minutes)
