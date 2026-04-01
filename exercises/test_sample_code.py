"""Tests for exercises/sample_code.py."""

import pytest
from sample_code import celsius_to_fahrenheit, slugify


def test_celsius_to_fahrenheit_freezing_point():
    """Verifies that 0°C converts to 32°F (freezing point of water)."""
    assert celsius_to_fahrenheit(0.0) == 32.0


def test_celsius_to_fahrenheit_boiling_point():
    """Verifies that 100°C converts to 212°F (boiling point of water)."""
    assert celsius_to_fahrenheit(100.0) == 212.0


def test_celsius_to_fahrenheit_negative_crossover():
    """Verifies that -40°C equals -40°F (the scale crossover point)."""
    assert celsius_to_fahrenheit(-40.0) == -40.0


def test_celsius_to_fahrenheit_invalid_type():
    """Verifies that passing a non-numeric type raises TypeError."""
    with pytest.raises(TypeError):
        celsius_to_fahrenheit("hot")  # type: ignore


def test_slugify_basic_two_words():
    """Basic two-word input becomes hyphenated lowercase slug."""
    assert slugify("Hello World") == "hello-world"


def test_slugify_leading_trailing_spaces():
    """Leading and trailing spaces are stripped."""
    assert slugify("  hello world  ") == "hello-world"


def test_slugify_multiple_spaces_between_words():
    """Multiple spaces between words collapse to a single hyphen."""
    assert slugify("hello   world") == "hello-world"


def test_slugify_special_chars_removed():
    """Special characters are removed."""
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_underscores_become_hyphens():
    """Underscores are treated as separators and become hyphens."""
    assert slugify("hello_world") == "hello-world"


def test_slugify_existing_hyphens_preserved():
    """Existing hyphens are kept."""
    assert slugify("hello-world") == "hello-world"


def test_slugify_leading_trailing_hyphens_stripped():
    """Leading and trailing hyphens are removed."""
    assert slugify("--hello--") == "hello"


def test_slugify_mixed_case():
    """Mixed-case input is lowercased."""
    assert slugify("GitHub Copilot Is GREAT") == "github-copilot-is-great"


def test_slugify_numbers_preserved():
    """Numbers are preserved in the slug."""
    assert slugify("Python 3 rocks") == "python-3-rocks"


def test_slugify_empty_string():
    """Empty string returns empty string."""
    assert slugify("") == ""


def test_slugify_whitespace_only():
    """Whitespace-only string returns empty string."""
    assert slugify("   ") == ""


def test_slugify_single_word():
    """Single word is lowercased with no hyphens."""
    assert slugify("Python") == "python"
