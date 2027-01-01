"""Solve the zebra puzzle."""

from itertools import permutations

def _valid_hobbies(hobbies, pets, colors, drinks, japanese):
    """Check whether all hobby-related clues are satisfied."""
    dancing, painter, reading, football, chess = hobbies
    _, snails, fox, horse, _ = pets
    _, _, _, orange_juice, _ = drinks
    _, _, _, yellow, _ = colors

    conditions = (
        snails == dancing,
        yellow == painter,
        football == orange_juice,
        chess == japanese,
        abs(reading - fox) == 1,
        abs(painter - horse) == 1,
    )

    return all(conditions)

def _find_solution(houses):
    """Find a valid arrangement of all five categories."""
    for colors in permutations(houses):
        red, green, ivory, _, blue = colors

        if green != ivory + 1 or blue != 1:
            continue

        for nationalities in permutations(houses):
            english, spanish, ukrainian, norwegian, japanese = nationalities

            if norwegian != 0 or english != red:
                continue

            for drinks in permutations(houses):
                coffee, tea, milk, orange_juice, water = drinks

                if coffee != green or tea != ukrainian or milk != 2:
                    continue

                for pets in permutations(houses):
                    dog, _, _, _, zebra = pets

                    if dog != spanish:
                        continue

                    for hobbies in permutations(houses):
                        if not _valid_hobbies(
                            hobbies, pets, colors, drinks, japanese
                        ):
                            continue

                        return nationalities, water, zebra

    return None

def _solve_puzzle():
    """Return the nationalities of the water drinker and zebra owner."""
    solution = _find_solution(range(5))

    nationalities, water, zebra = solution

    names = ("English", "Spanish", "Ukrainian", "Norwegian", "Japanese")

    water_drinker = next(
        name for name, position in zip(names, nationalities)
        if position == water
    )

    zebra_owner = next(
        name for name, position in zip(names, nationalities)
        if position == zebra
    )

    return water_drinker, zebra_owner

def drinks_water():
    """Return the nationality of the person who drinks water."""
    return _solve_puzzle()[0]

def owns_zebra():
    """Return the nationality of the person who owns the zebra."""
    return _solve_puzzle()[1]
