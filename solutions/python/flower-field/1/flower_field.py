"""Module for annotating a flower field."""

def annotate(garden):
    """Count adjacent flowers for every empty cell in the garden."""

    if not garden:
        return []

    row_count = len(garden)
    column_count = len(garden[0])

    if any(len(row) != column_count for row in garden):
        raise ValueError("The board is invalid with current input.")

    if any(
        character not in (" ", "*")
        for row in garden
        for character in row
    ):
        raise ValueError("The board is invalid with current input.")

    result = []

    for row_index in range(row_count):
        new_row = ""

        for column_index in range(column_count):
            if garden[row_index][column_index] == "*":
                new_row += "*"
                continue

            flower_count = 0

            for row_offset in (-1, 0, 1):
                for column_offset in (-1, 0, 1):

                    if row_offset == 0 and column_offset == 0:
                        continue

                    neighbor_row = row_index + row_offset
                    neighbor_column = column_index + column_offset

                    if (
                        0 <= neighbor_row < row_count
                        and 0 <= neighbor_column < column_count
                        and garden[neighbor_row][neighbor_column] == "*"
                    ):
                        flower_count += 1

            if flower_count == 0:
                new_row += " "
            else:
                new_row += str(flower_count)

        result.append(new_row)

    return result