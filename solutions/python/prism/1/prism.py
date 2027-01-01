"""Find the sequence of prisms hit by a laser beam."""

import math


def _find_next_prism(x, y, angle, prisms, previous_id):
    """Find the nearest prism in the direction of the laser."""
    radians = math.radians(angle)

    direction_x = math.cos(radians)
    direction_y = math.sin(radians)

    nearest_prism = None
    nearest_distance = float("inf")

    for prism in prisms:
        if prism["id"] == previous_id:
            continue

        distance_x = prism["x"] - x
        distance_y = prism["y"] - y

        along = (
            distance_x * direction_x
            + distance_y * direction_y
        )

        off = abs(
            distance_x * direction_y
            - distance_y * direction_x
        )

        if along > 0 and off < along * 0.001:
            if along < nearest_distance:
                nearest_distance = along
                nearest_prism = prism

    return nearest_prism


def find_sequence(start, prisms):
    """Return the IDs of the prisms hit by the laser beam."""
    x = start["x"]
    y = start["y"]
    angle = start["angle"]

    sequence = []
    previous_id = None

    while True:
        prism = _find_next_prism(
            x, y, angle, prisms, previous_id
        )

        if prism is None:
            break

        sequence.append(prism["id"])

        x = prism["x"]
        y = prism["y"]
        angle += prism["angle"]

        previous_id = prism["id"]

    return sequence
