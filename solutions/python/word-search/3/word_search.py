"""Find words in a word search puzzle."""


class Point:
    """Represent a position in the puzzle."""

    def __init__(self, horizontal_position, vertical_position):
        """Initialize a point with its coordinates."""
        self.horizontal_position = horizontal_position
        self.vertical_position = vertical_position

    def __eq__(self, other):
        """Compare two points by their coordinates."""
        if not isinstance(other, Point):
            return False

        return (
            self.horizontal_position == other.horizontal_position
            and self.vertical_position == other.vertical_position
        )

    def __hash__(self):
        """Return a hash based on the point coordinates."""
        return hash(
            (self.horizontal_position, self.vertical_position)
        )


class WordSearch:
    """Search for words in a rectangular letter grid."""

    def __init__(self, puzzle):
        """Initialize the puzzle."""
        self.puzzle = puzzle
        self.rows = len(puzzle)
        self.columns = len(puzzle[0]) if puzzle else 0

    def search(self, word):
        """Return the starting and ending positions of a word."""
        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0),
            (1, 1),
            (1, -1),
            (-1, 1),
            (-1, -1),
        ]

        for row in range(self.rows):
            for column in range(self.columns):
                for direction_row, direction_column in directions:
                    if self._matches(
                        word,
                        row,
                        column,
                        direction_row,
                        direction_column,
                    ):
                        end_row = (
                            row + (len(word) - 1) * direction_row
                        )
                        end_column = (
                            column + (len(word) - 1) * direction_column
                        )

                        return (
                            Point(column, row),
                            Point(end_column, end_row),
                        )

        return None

    def _matches(
        self,
        word,
        row,
        column,
        direction_row,
        direction_column,
    ):
        """Check whether a word matches in a given direction."""
        for index, letter in enumerate(word):
            current_row = row + index * direction_row
            current_column = column + index * direction_column

            if not (
                0 <= current_row < self.rows
                and 0 <= current_column < self.columns
            ):
                return False

            if self.puzzle[current_row][current_column] != letter:
                return False

        return True

    def __len__(self):
        """Return the number of rows in the puzzle."""
        return self.rows
