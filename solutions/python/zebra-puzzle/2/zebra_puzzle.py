"""Solve the zebra puzzle."""

def _solve_puzzle():
    """Return the nationalities of the water drinker and zebra owner."""
    houses = range(5)

    for colors in __import__("itertools").permutations(houses):
        red, green, ivory, yellow, blue = colors

        if green != ivory + 1 or blue != 1:
            continue

        for nationalities in __import__("itertools").permutations(houses):
            english, spanish, ukrainian, norwegian, japanese = nationalities

            if norwegian != 0 or english != red:
                continue

            for drinks in __import__("itertools").permutations(houses):
                coffee, tea, milk, orange_juice, water = drinks

                if coffee != green or tea != ukrainian or milk != 2:
                    continue

                for pets in __import__("itertools").permutations(houses):
                    dog, snails, fox, horse, zebra = pets

                    if dog != spanish:
                        continue

                    for hobbies in __import__("itertools").permutations(houses):
                        dancing, painter, reading, football, chess = hobbies

                        if (
                            snails != dancing
                            or yellow != painter
                            or football != orange_juice
                            or chess != japanese
                            or abs(reading - fox) != 1
                            or abs(painter - horse) != 1
                        ):
                            continue

                        return (
                            next(
                                name for name, position in zip(
                                    ("English", "Spanish", "Ukrainian",
                                     "Norwegian", "Japanese"),
                                    nationalities
                                ) if position == water
                            ),
                            next(
                                name for name, position in zip(
                                    ("English", "Spanish", "Ukrainian",
                                     "Norwegian", "Japanese"),
                                    nationalities
                                ) if position == zebra
                            )
                        )

    return None

def drinks_water():
    """Return the nationality of the person who drinks water."""
    return _solve_puzzle()[0]

def owns_zebra():
    """Return the nationality of the person who owns the zebra."""
    return _solve_puzzle()[1]
