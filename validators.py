# ✅ SIMPLE VALIDATORS

def is_email(email: str) -> bool:
    return "@" in email and "." in email


def is_positive(number: int) -> bool:
    return number > 0


def is_non_empty(value: str) -> bool:
    return bool(value.strip())