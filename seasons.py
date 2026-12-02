from datetime import date
import re
import sys
import inflect

ENGINE = inflect.engine()
MINUTES_PER_DAY = 24 * 60


def main():
    birth_str = input("Date of Birth: ").strip()
    birth_date = parse_date(birth_str)
    minutes = calculate_minutes(birth_date, date.today())
    print(format_minutes_in_words(minutes))


def parse_date(value: str) -> date:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        sys.exit("Invalid date format")
    try:
        year, month, day = map(int, value.split("-"))
        return date(year, month, day)
    except ValueError:
        sys.exit("Invalid date")


def calculate_minutes(birth_date: date, today: date) -> int:
    if birth_date > today:
        sys.exit("Date in the future")
    delta = today - birth_date
    return round(delta.days * MINUTES_PER_DAY)


def format_minutes_in_words(minutes: int) -> str:
    words = ENGINE.number_to_words(minutes, andword="")
    words = re.sub(r"\s+", " ", words).strip()
    unit = "minute" if minutes == 1 else "minutes"
    return f"{words.capitalize()} {unit}"


if __name__ == "__main__":
    main()
