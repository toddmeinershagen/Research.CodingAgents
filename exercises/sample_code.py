"""
Exercise code for learning GitHub Copilot features.
This file contains intentional bugs and missing docs — used for slash command exercises.
"""

# -----------------------------------------------------------------
# EXERCISE 1 target: broken code for /fix
# -----------------------------------------------------------------

def calculate_average(numbers: list[float]) -> float:
    """Return the average of a list of numbers, or 0.0 for an empty list."""
    if not numbers:
        return 0.0
    total = 0.0
    for n in numbers:
        total += n
    return total / len(numbers)


# -----------------------------------------------------------------
# EXERCISE 2 target: no docstrings — for /doc and prompt exercise
# -----------------------------------------------------------------

def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a temperature from Celsius to Fahrenheit."""
    return (celsius * 9 / 5) + 32


def fahrenheit_to_celsius(fahrenheit: float) -> float:
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5 / 9


def is_comfortable_temperature(celsius: float) -> bool:
    """Return True if the temperature in Celsius is within a comfortable range (18–24 °C)."""
    return 18.0 <= celsius <= 24.0


# -----------------------------------------------------------------
# EXERCISE 3 target: complex logic — for /explain and agent exercises
# -----------------------------------------------------------------

def run_length_encode(text: str) -> list[tuple[str, int]]:
    """Encode a string as a list of (character, count) tuples using run-length encoding."""
    if not text:
        return []
    result = []
    current_char = text[0]
    count = 1
    for char in text[1:]:
        if char == current_char:
            count += 1
        else:
            result.append((current_char, count))
            current_char = char
            count = 1
    result.append((current_char, count))
    return result


# -----------------------------------------------------------------
# EXERCISE 4 target: missing tests — for /tests and prompt exercise
# -----------------------------------------------------------------

def slugify(text: str) -> str:
    """Convert a string to a URL-friendly slug."""
    import re
    text = text.lower().strip()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[\s_-]+', '-', text)
    text = re.sub(r'^-+|-+$', '', text)
    return text
