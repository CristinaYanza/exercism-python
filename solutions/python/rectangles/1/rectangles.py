"""Module to count rectangles in an ASCII diagram."""

def rectangles(strings):
    """Count all rectangles formed in an ASCII diagram."""

    count = 0

    if not strings:
        return 0

    height = len(strings)
    width = len(strings[0])

    for top in range(height):
        for left in range(width):

            if strings[top][left] != "+":
                continue

            for right in range(left + 1, width):

                if strings[top][right] != "+":
                    continue

                if not all(
                    char in "-+"
                    for char in strings[top][left + 1:right]
                ):
                    continue

                for bottom in range(top + 1, height):

                    if strings[bottom][left] != "+":
                        continue

                    if strings[bottom][right] != "+":
                        continue

                    horizontal = all(
                        char in "-+"
                        for char in strings[bottom][left + 1:right]
                    )

                    vertical = all(
                        strings[row][left] in "|+"
                        and strings[row][right] in "|+"
                        for row in range(top + 1, bottom)
                    )

                    if horizontal and vertical:
                        count += 1

    return count