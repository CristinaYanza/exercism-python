"""Implement the affine cipher."""

from math import gcd


def encode(plain_text, multiplier, offset):
    """Encode a message using the affine cipher."""
    if gcd(multiplier, 26) != 1:
        raise ValueError("a and m must be coprime.")

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    encrypted = ""

    for character in plain_text.lower():
        if character.isalpha():
            position = alphabet.index(character)
            new_position = (multiplier * position + offset) % 26
            encrypted += alphabet[new_position]

        elif character.isdigit():
            encrypted += character

    groups = [
        encrypted[index:index + 5]
        for index in range(0, len(encrypted), 5)
    ]

    return " ".join(groups)


def decode(ciphered_text, multiplier, offset):
    """Decode a message using the affine cipher."""
    if gcd(multiplier, 26) != 1:
        raise ValueError("a and m must be coprime.")

    alphabet = "abcdefghijklmnopqrstuvwxyz"
    decrypted = ""

    inverse = pow(multiplier, -1, 26)

    for character in ciphered_text.lower():
        if character.isalpha():
            position = alphabet.index(character)
            new_position = (inverse * (position - offset)) % 26
            decrypted += alphabet[new_position]

        elif character.isdigit():
            decrypted += character

    return decrypted
