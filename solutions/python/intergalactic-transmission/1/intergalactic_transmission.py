"""Transmit and decode messages using even parity."""

def transmit_sequence(message):
    """Encode a message by adding an even parity bit to every seven data bits."""
    binary_message = ''.join(format(byte, '08b') for byte in message)

    transmitted = bytearray()

    for index in range(0, len(binary_message), 7):
        data_bits = binary_message[index:index + 7]

        data_bits = data_bits.ljust(7, '0')

        parity_bit = str(data_bits.count('1') % 2)

        transmitted_byte = data_bits + parity_bit

        transmitted.append(int(transmitted_byte, 2))

    return bytes(transmitted)


def decode_message(message):
    """Decode a transmitted message after checking its parity bits."""
    decoded_bits = []

    for byte in message:
        binary_byte = format(byte, '08b')

        if binary_byte.count('1') % 2 != 0:
            raise ValueError("wrong parity")

        decoded_bits.append(binary_byte[:7])

    binary_message = ''.join(decoded_bits)

    decoded_bytes = bytearray()

    for index in range(0, len(binary_message), 8):
        data_bits = binary_message[index:index + 8]

        if len(data_bits) == 8:
            decoded_bytes.append(int(data_bits, 2))

    return bytes(decoded_bytes)