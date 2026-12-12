"""Find the smallest and largest palindromic products in a range."""

def find_palindrome(min_factor, max_factor, find_largest):
    """Find a palindrome and all its factor pairs."""

    if min_factor > max_factor:
        raise ValueError("min must be <= max")

    palindrome = None
    factors = []

    if find_largest:
        first_range = range(max_factor, min_factor - 1, -1)
    else:
        first_range = range(min_factor, max_factor + 1)

    for first_factor in first_range:

        if palindrome is not None:
            if find_largest and first_factor * max_factor < palindrome:
                break
            if not find_largest and first_factor * first_factor > palindrome:
                break

        second_range = range(first_factor, max_factor + 1)

        if find_largest:
            second_range = range(max_factor, first_factor - 1, -1)

        for current_factor in second_range:

            product = first_factor * current_factor

            if palindrome is not None:
                if find_largest and product < palindrome:
                    break
                if not find_largest and product > palindrome:
                    break

            if str(product) == str(product)[::-1]:

                if palindrome != product:
                    palindrome = product
                    factors = []

                factors.append([first_factor, current_factor])

    return palindrome, factors

def largest(min_factor, max_factor):
    """Find the largest palindrome and all its factor pairs."""

    return find_palindrome(min_factor, max_factor, True)


def smallest(min_factor, max_factor):
    """Find the smallest palindrome and all its factor pairs."""

    return find_palindrome(min_factor, max_factor, False)