"""Reverse a string using Unicode grapheme clusters."""

import unicodedata

def reverse(text):
    """Return the text with its grapheme clusters reversed."""
    characters = [
        str(segment)
        for segment in unicodedata.iter_graphemes(text)
    ]

    return "".join(reversed(characters))
