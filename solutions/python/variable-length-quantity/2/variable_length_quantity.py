"""Module for encoding and decoding variable length quantities."""

def encode(numbers):
    """Encode a list of integers into VLQ bytes."""
    result = []

    for original_number in numbers:
        if original_number == 0:
            result.append(0)
            continue

        number = original_number
        encoded_bytes = []

        while number > 0:
            byte = number & 0x7F
            encoded_bytes.insert(0, byte)
            number >>= 7

        for index in range(len(encoded_bytes) - 1):
            encoded_bytes[index] |= 0x80

        result.extend(encoded_bytes)

    return result

def decode(bytes_):
    """Decode VLQ bytes into a list of integers."""
    result = []
    number = 0

    for byte in bytes_:
        number = (number << 7) | (byte & 0x7F)

        if byte < 0x80:
            result.append(number)
            number = 0

    if bytes_ and bytes_[-1] >= 0x80:
        raise ValueError("incomplete sequence")

    return result