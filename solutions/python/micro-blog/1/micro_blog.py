"""Functions for a very short microblog."""

import unicodedata

def truncate(phrase):
    """Truncate a phrase to five perceived characters."""
    characters = [
        str(segment)
        for segment in unicodedata.iter_graphemes(phrase)
    ]

    result = "".join(characters[:5])

    direction = "L"

    for character in phrase:
        bidi = unicodedata.bidirectional(character)

        if bidi in ("L", "R", "AL"):
            direction = bidi
            break

    if direction in ("R", "AL"):
        return result.lstrip()

    return result.rstrip()
