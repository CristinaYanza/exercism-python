"""Find the smallest and largest palindromic products in a range."""

def is_outside_range(candidate, palindrome, comparison_direction):
    """Check whether a product can improve the current palindrome."""

    return (
        palindrome is not None
        and (candidate - palindrome) * comparison_direction < 0
    )

def find_palindrome(min_factor, max_factor, find_largest):
    """Find a palindrome and all its factor pairs."""

    if min_factor > max_factor:
        raise ValueError("min must be <= max")

    step = -1 if find_largest else 1
    comparison_direction = 1 if find_largest else -1

    first_start = max_factor if find_largest else min_factor
    first_stop = min_factor - 1 if find_largest else max_factor + 1

    palindrome = None
    factors = []

    for first_factor in range(first_start, first_stop, step):

        boundary = (
            first_factor * max_factor
            if find_largest
            else first_factor * first_factor
        )

        if is_outside_range(
            boundary, palindrome, comparison_direction
        ):
            break

        second_start = max_factor if find_largest else first_factor
        second_stop = first_factor - 1 if find_largest else max_factor + 1

        for second_factor in range(second_start, second_stop, step):

            product = first_factor * second_factor

            if is_outside_range(
                product, palindrome, comparison_direction
            ):
                break

            if str(product) == str(product)[::-1]:

                if product != palindrome:
                    palindrome = product
                    factors = []

                factors.append([first_factor, second_factor])

    return palindrome, factors

def largest(min_factor, max_factor):
    """Find the largest palindrome and all its factor pairs."""

    return find_palindrome(min_factor, max_factor, True)

def smallest(min_factor, max_factor):
    """Find the smallest palindrome and all its factor pairs."""

    return find_palindrome(min_factor, max_factor, False)