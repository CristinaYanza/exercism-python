"""Module for finding valid Killer Sudoku combinations."""

from itertools import combinations as get_combinations


def combinations(target, size, exclude):
    """Return sorted combinations that satisfy the Killer Sudoku rules."""

    if size < 1 or size > 9:
        return []

    result = []

    for numbers in get_combinations(range(1, 10), size):
        if sum(numbers) == target and not any(
            number in exclude for number in numbers
        ):
            result.append(list(numbers))

    return result