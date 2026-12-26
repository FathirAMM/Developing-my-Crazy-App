"""Text actions for the name keyboard, with no GUI so they can be tested."""

NAME = "ABDUL FATHIR"
STUDENT_ID = "S-15109"


def name_letters(name=NAME):
    """The keyboard keys: each letter of the name once, in the order it first appears."""
    seen = []
    for ch in name.upper():
        if ch.isalpha() and ch not in seen:
            seen.append(ch)
    return seen


def add(text, letter):
    return text + letter


def backspace(text):
    return text[:-1]


def reverse(text):
    return text[::-1]


def is_name(text, name=NAME):
    """True when the typed text spells the name, ignoring case and extra spaces."""
    return " ".join(text.split()).upper() == name.upper()
