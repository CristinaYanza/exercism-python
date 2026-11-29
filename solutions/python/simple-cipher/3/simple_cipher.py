"""Module implementing a simple Vigenere cipher."""

import secrets
import string


class Cipher:
    """Encode and decode text using a Vigenere cipher."""

    def __init__(self, key=None):
        """Initialize the cipher with a given or random key."""
        if key is None:
            self.key = "".join(
                secrets.choice(string.ascii_lowercase)
                for position in range(100)
            )
        else:
            if not key or not key.isalpha() or not key.islower():
                raise ValueError("Invalid key")

            self.key = key

    def encode(self, text):
        """Encode plaintext using the cipher key."""
        result = ""

        for index, letter in enumerate(text):
            shift = ord(self.key[index % len(self.key)]) - ord("a")
            new_letter = chr(
                (ord(letter) - ord("a") + shift) % 26 + ord("a")
            )
            result += new_letter

        return result

    def decode(self, text):
        """Decode ciphertext using the cipher key."""
        result = ""

        for index, letter in enumerate(text):
            shift = ord(self.key[index % len(self.key)]) - ord("a")
            new_letter = chr(
                (ord(letter) - ord("a") - shift) % 26 + ord("a")
            )
            result += new_letter

        return result