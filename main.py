def check_email(email):
  if "@" not in email or "." not in email.split("@")[-1]:
    return False
  a, b = email.split("@")
  c, d = b.split(".")[0], b.split(".")[-1]
  return len(a) >= 3 and len(c) >= 3 and len(d) >= 3


def check_len(p):
  return len(p) >= 8


def check_spec(p):
  return any(c in "!@#$%^&*()_+-=[]{};':\",./<>?" for c in p)


def check_upper(p):
  return any(c.isupper() for c in p)


def check_lower(p):
  return any(c.islower() for c in p)


def check_digit(p):
  return any(c.isdigit() for c in p)


mail = input("Почта: ")
print("OK" if check_email(mail) else "Ошибка")

pwd = input("Пароль: ")
print(
    "OK"
    if (
        check_len(pwd)
        and check_spec(pwd)
        and check_upper(pwd)
        and check_lower(pwd)
        and check_digit(pwd)
    )
    else "Ошибка"
)


