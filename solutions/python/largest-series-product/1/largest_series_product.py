""" Calculate the largest product of consecutive digits in a series. """

def largest_product(series, size):
    """
    Return the largest product of consecutive digits.

    Raise ValueError if the input is invalid.
    """

    if size < 0:
        raise ValueError("span must not be negative")

    if size > len(series):
        raise ValueError("span must not exceed string length")

    if not series.isdigit() and series != "":
        raise ValueError("digits input must only contain digits")

    if size == 0:
        return 1

    products = []

    for index in range(len(series) - size + 1):
        product = 1

        for digit in series[index:index + size]:
            product *= int(digit)

        products.append(product)

    return max(products)