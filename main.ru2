def check_email(email: str) -> bool:
    if "@" not in email or "." not in email.split("@")[-1]:
        return False
    a, b = email.split("@")
    c, d = b.split(".")[0], b.split(".")[-1]
    return len(a) >= 3 and len(c) >= 3 and len(d) >= 3


def check_len(p: str) -> bool:
    return len(p) >= 8


def check_spec(p: str) -> bool:
    return any(c in "!@#$%^&*()_+-=[]{};':\",./<>?" for c in p)


def check_upper(p: str) -> bool:
    return any(c.isupper() for c in p)


def check_lower(p: str) -> bool:
    return any(c.islower() for c in p)


def check_digit(p: str) -> bool:
    return any(c.isdigit() for c in p)


def validate_user(email: str, password: str) -> list:
    errors = []
    if not check_email(email):
        errors.append("Неправильный email")
    if not (check_len(password) and check_spec(password) and check_upper(password) and check_lower(password) and check_digit(password)):
        errors.append("Неправильный пароль")
    return errors
