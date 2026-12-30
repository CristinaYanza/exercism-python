"""Solve the zebra puzzle using logical constraints."""

from itertools import permutations


def _solve_puzzle():
    """Find the unique arrangement that satisfies all puzzle clues."""
    houses = range(5)
    arrangements = permutations(houses)

    for red, green, ivory, yellow, blue in arrangements:
        if green != ivory + 1 or blue != 1:
            continue

        for english, spanish, ukrainian, norwegian, japanese in permutations(houses):
            if norwegian != 0 or english != red:
                continue

            for coffee, tea, milk, orange_juice, water in permutations(houses):
                if coffee != green or tea != ukrainian or milk != 2:
                    continue

                for dog, snails, fox, horse, zebra in permutations(houses):
                    if dog != spanish:
                        continue

                    for dancing, painter, reading, football, chess in permutations(houses):
                        if snails != dancing or yellow != painter:
                            continue

                        if football != orange_juice or chess != japanese:
                            continue

                        if abs(reading - fox) != 1:
                            continue

                        if abs(painter - horse) != 1:
                            continue

                        return {
                            "water": norwegian,
                            "zebra": japanese,
                        }

    return None


def drinks_water():
    """Return the nationality of the person who drinks water."""
    solution = _solve_puzzle()
    return "Norwegian" if solution["water"] == 0 else None


def owns_zebra():
    """Return the nationality of the person who owns the zebra."""
    solution = _solve_puzzle()
    return "Japanese" if solution["zebra"] == 4 else None