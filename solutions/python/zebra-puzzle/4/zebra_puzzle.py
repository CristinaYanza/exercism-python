"""Solve the zebra puzzle."""

from itertools import permutations


def _color_arrangements(houses):
    """Generate color arrangements that satisfy the color clues."""
    for colors in permutations(houses):
        red = colors[0]
        green = colors[1]
        ivory = colors[2]
        blue = colors[4]

        if green == ivory + 1 and blue == 1:
            yield colors


def _nationality_arrangements(colors, houses):
    """Generate nationality arrangements that satisfy the clues."""
    red = colors[0]

    for nationalities in permutations(houses):
        english = nationalities[0]
        norwegian = nationalities[3]

        if norwegian == 0 and english == red:
            yield nationalities


def _drink_arrangements(colors, nationalities, houses):
    """Generate drink arrangements that satisfy the drink clues."""
    green = colors[1]
    ukrainian = nationalities[2]

    for drinks in permutations(houses):
        coffee = drinks[0]
        tea = drinks[1]
        milk = drinks[2]

        if coffee == green and tea == ukrainian and milk == 2:
            yield drinks


def _pet_arrangements(nationalities, houses):
    """Generate pet arrangements that satisfy the pet clues."""
    spanish = nationalities[1]

    for pets in permutations(houses):
        dog = pets[0]

        if dog == spanish:
            yield pets


def _hobby_arrangements(pets, colors, drinks, nationalities, houses):
    """Generate hobby arrangements that satisfy all hobby clues."""
    snails = pets[1]
    fox = pets[2]
    horse = pets[3]
    japanese = nationalities[4]
    yellow = colors[3]
    orange_juice = drinks[3]

    for hobbies in permutations(houses):
        dancing = hobbies[0]
        painter = hobbies[1]
        reading = hobbies[2]
        football = hobbies[3]
        chess = hobbies[4]

        valid = (
            snails == dancing
            and yellow == painter
            and football == orange_juice
            and chess == japanese
            and abs(reading - fox) == 1
            and abs(painter - horse) == 1
        )

        if valid:
            yield hobbies


def _solve_puzzle():
    """Find the nationalities of the water drinker and zebra owner."""
    houses = range(5)

    solutions = (
        (nationalities, drinks[4], pets[4], hobbies)
        for colors in _color_arrangements(houses)
        for nationalities in _nationality_arrangements(colors, houses)
        for drinks in _drink_arrangements(colors, nationalities, houses)
        for pets in _pet_arrangements(nationalities, houses)
        for hobbies in _hobby_arrangements(
            pets, colors, drinks, nationalities, houses
        )
    )

    return next(solutions, None)


def _nationality_at_position(nationalities, position):
    """Find the nationality at a given house position."""
    names = ("English", "Spanish", "Ukrainian", "Norwegian", "Japanese")

    for name, house_position in zip(names, nationalities):
        if house_position == position:
            return name

    return None


def drinks_water():
    """Return the nationality of the person who drinks water."""
    solution = _solve_puzzle()
    return _nationality_at_position(solution[0], solution[1])


def owns_zebra():
    """Return the nationality of the person who owns the zebra."""
    solution = _solve_puzzle()
    return _nationality_at_position(solution[0], solution[2])
