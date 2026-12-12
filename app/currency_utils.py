import re

from app.exceptions import BadInput

_AMOUNT = re.compile(r"\d+\.\d{2}")


def to_float(value):
    if isinstance(value, str):
        value = value.strip().replace("Rs", "").replace("₹", "")
    return float(value)


def round_rupees(value):
    return round(to_float(value), 2)


def as_money(value):
    # Sometimes a string, sometimes a float. Callers guess.
    if isinstance(value, str):
        return f"{round_rupees(value):.2f}"
    return round(value, 2)


def parse_amount(value):
    """Turn a rupee string with two decimals, such as "100.00", into whole paise."""
    if not isinstance(value, str) or not _AMOUNT.fullmatch(value):
        raise BadInput("amount")
    rupees, paise = value.split(".")
    total = int(rupees) * 100 + int(paise)
    if total <= 0:
        raise BadInput("amount")
    return total


def format_paise(paise):
    sign = "-" if paise < 0 else ""
    rupees, rest = divmod(abs(paise), 100)
    return f"{sign}{rupees}.{rest:02d}"


def split_paise(total, count):
    """Split evenly; each leftover paisa goes to the earliest names."""
    base, leftover = divmod(total, count)
    return [base + 1 if index < leftover else base for index in range(count)]
