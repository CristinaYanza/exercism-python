"""Complete missing information about a jigsaw puzzle."""


def jigsaw_data(puzzle):
    """Calculate all puzzle details from the available information."""
    known_pieces = puzzle.get("pieces")
    known_border = puzzle.get("border")
    known_inside = puzzle.get("inside")
    known_rows = puzzle.get("rows")
    known_columns = puzzle.get("columns")
    known_ratio = puzzle.get("aspect_ratio")
    known_format = puzzle.get("format")

    candidates = set()

    # Generate candidates using the total number of pieces.
    if known_pieces is not None and known_pieces > 0:
        for rows in range(1, int(known_pieces ** 0.5) + 1):
            if known_pieces % rows == 0:
                columns = known_pieces // rows
                candidates.add((rows, columns))
                candidates.add((columns, rows))

    # Generate candidates using the number of border pieces.
    elif known_border is not None and known_border > 0:
        candidates.add((1, known_border))
        candidates.add((known_border, 1))

        total_dimensions = (known_border + 4) // 2

        if (known_border + 4) % 2 == 0:
            for rows in range(2, total_dimensions):
                columns = total_dimensions - rows

                if columns >= 2:
                    candidates.add((rows, columns))
                    candidates.add((columns, rows))

    # Generate candidates using the number of inside pieces.
    elif known_inside is not None and known_inside > 0:
        for inside_rows in range(1, int(known_inside ** 0.5) + 1):
            if known_inside % inside_rows == 0:
                inside_columns = known_inside // inside_rows

                rows = inside_rows + 2
                columns = inside_columns + 2

                candidates.add((rows, columns))
                candidates.add((columns, rows))

    # Generate a candidate using rows and columns.
    elif known_rows is not None and known_columns is not None:
        candidates.add((known_rows, known_columns))

    # A square puzzle has the same number of rows and columns.
    elif known_rows is not None and known_format == "square":
        candidates.add((known_rows, known_rows))

    elif known_columns is not None and known_format == "square":
        candidates.add((known_columns, known_columns))

    # Calculate the missing dimension using the aspect ratio.
    elif known_rows is not None and known_ratio is not None:
        columns = round(known_rows * known_ratio)

        if columns > 0:
            candidates.add((known_rows, columns))

    elif known_columns is not None and known_ratio is not None:
        if known_ratio > 0:
            rows = round(known_columns / known_ratio)

            if rows > 0:
                candidates.add((rows, known_columns))

    else:
        raise ValueError("Insufficient data")

    solutions = []

    for rows, columns in candidates:
        if rows < 1 or columns < 1:
            continue

        pieces = rows * columns

        if rows == 1 or columns == 1:
            border = pieces
            inside = 0
        else:
            border = 2 * rows + 2 * columns - 4
            inside = (rows - 2) * (columns - 2)

        aspect_ratio = columns / rows

        if aspect_ratio < 1:
            puzzle_format = "portrait"
        elif aspect_ratio == 1:
            puzzle_format = "square"
        else:
            puzzle_format = "landscape"

        if known_pieces is not None and pieces != known_pieces:
            continue

        if known_border is not None and border != known_border:
            continue

        if known_inside is not None and inside != known_inside:
            continue

        if known_rows is not None and rows != known_rows:
            continue

        if known_columns is not None and columns != known_columns:
            continue

        if known_ratio is not None:
            if abs(aspect_ratio - known_ratio) > 1e-7:
                continue

        if known_format is not None and puzzle_format != known_format:
            continue

        solutions.append({
            "pieces": pieces,
            "border": border,
            "inside": inside,
            "rows": rows,
            "columns": columns,
            "aspect_ratio": aspect_ratio,
            "format": puzzle_format,
        })

    if not solutions:
        raise ValueError("Contradictory data")

    if len(solutions) > 1:
        raise ValueError("Insufficient data")

    return solutions[0]
