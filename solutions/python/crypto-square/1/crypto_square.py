"""Module to encode text using the crypto square cipher."""

def cipher_text(plain_text):
    """Normalize and encode text using a crypto square."""

    normalized = ""

    for character in plain_text.lower():
        if character.isalnum():
            normalized += character

    if not normalized:
        return ""

    length = len(normalized)

    columns = 1

    while columns * columns < length:
        columns += 1

    rows = columns - 1

    if rows * columns < length:
        rows = columns

    rectangle = []

    for index in range(0, length, columns):
        row = normalized[index:index + columns]
        rectangle.append(row)

    result = []

    for column in range(columns):
        chunk = ""

        for row in rectangle:
            if column < len(row):
                chunk += row[column]
            else:
                chunk += " "

        result.append(chunk)

    return " ".join(result)