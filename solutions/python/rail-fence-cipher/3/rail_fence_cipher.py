"""Module for encoding and decoding messages with the rail fence cipher."""

def encode(message, rails):
    """Encode a message using the rail fence cipher."""

    if rails == 1:
        return message

    fence = [[] for rail_index in range(rails)]

    current_rail = 0
    direction = 1

    for character in message:
        fence[current_rail].append(character)

        if current_rail == 0:
            direction = 1
        elif current_rail == rails - 1:
            direction = -1

        current_rail += direction

    return "".join(
        character
        for rail in fence
        for character in rail
    )

def decode(encoded_message, rails):
    """Decode a message using the rail fence cipher."""

    if rails == 1:
        return encoded_message

    pattern = []
    current_rail = 0
    direction = 1

    for character_index in range(len(encoded_message)):
        pattern.append(current_rail)

        if current_rail == 0:
            direction = 1
        elif current_rail == rails - 1:
            direction = -1

        current_rail += direction

    rail_counts = [
        pattern.count(rail_index)
        for rail_index in range(rails)
    ]

    fence = []
    position = 0

    for count in rail_counts:
        fence.append(list(encoded_message[position:position + count]))
        position += count

    rail_positions = [0] * rails
    result = []

    for rail_index in pattern:
        result.append(fence[rail_index][rail_positions[rail_index]])
        rail_positions[rail_index] += 1

    return "".join(result)