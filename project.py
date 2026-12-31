import re
from datetime import date


def main():
    print("Welcome to the Numerology Calculator!")

    name = input("Enter your full name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    birth_date_str = input("Enter your birth date (YYYY-MM-DD): ").strip()
    try:
        birth_date = parse_date(birth_date_str)
    except ValueError as e:
        print(f"Invalid date: {e}")
        return

    life_path = calculate_life_path(birth_date)
    expression = calculate_expression_number(name)
    soul_urge = calculate_soul_urge_number(name)

    print(f"\nHello, {name}!")
    print(f"Your Life Path Number is: {life_path}")
    print(f"Your Expression Number is: {expression}")
    print(f"Your Soul Urge Number is: {soul_urge}")


def parse_date(s):
    """Parse a date string in YYYY-MM-DD format into a date object.
    Raise ValueError if invalid."""
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        raise ValueError("Date must be in YYYY-MM-DD format.")
    try:
        y, m, d = map(int, s.split("-"))
        return date(y, m, d)
    except ValueError:
        raise ValueError("Invalid calendar date.")


def reduce_number(n):
    """Reduce a number to a single digit, preserving master numbers 11, 22, 33."""
    master_numbers = {11, 22, 33}
    while n > 9 and n not in master_numbers:
        n = sum(int(digit) for digit in str(n))
    return n


def calculate_life_path(birth_date):
    """Calculate Life Path number from birth date."""
    # Sum all digits in YYYYMMDD
    digits = f"{birth_date.year:04d}{birth_date.month:02d}{birth_date.day:02d}"
    total = sum(int(d) for d in digits)
    return reduce_number(total)


def letter_to_number(letter):
    """Map a letter A-Z to numerology value 1-9 using Pythagorean system."""
    letter = letter.upper()
    if not letter.isalpha():
        return 0
    # A=1, B=2, ..., I=9, J=1, etc.
    return (ord(letter) - ord('A')) % 9 + 1


def calculate_expression_number(name):
    """Calculate Expression (Destiny) number from full name."""
    total = sum(letter_to_number(ch) for ch in name if ch.isalpha())
    return reduce_number(total)


def calculate_soul_urge_number(name):
    """Calculate Soul Urge number from vowels in name."""
    vowels = set("AEIOU")
    total = sum(letter_to_number(ch) for ch in name if ch.upper() in vowels)
    return reduce_number(total)


def get_meaning(number):
    """Return a brief meaning for a numerology number (1-9, 11, 22, 33)."""
    meanings = {
        1: "Leadership, independence, new beginnings.",
        2: "Cooperation, diplomacy, sensitivity.",
        3: "Creativity, communication, self-expression.",
        4: "Stability, structure, hard work.",
        5: "Freedom, change, adventure.",
        6: "Responsibility, nurturing, harmony.",
        7: "Spirituality, analysis, introspection.",
        8: "Power, abundance, achievement.",
        9: "Compassion, humanitarianism, completion.",
        11: "Master Intuitive: inspiration and spiritual insight.",
        22: "Master Builder: turning dreams into reality.",
        33: "Master Teacher: compassion and healing.",
    }
    return meanings.get(number, "Unknown number.")


if __name__ == "__main__":
    main()
