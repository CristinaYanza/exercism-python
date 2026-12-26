"""Count territories of each player in a Go game."""

WHITE = "W"
BLACK = "B"
NONE = ""


class Board:
    """Count territories of each player in a Go game."""

    def __init__(self, board):
        self.board = board
        self.height = len(board)
        self.width = len(board[0]) if board else 0

    def _get_neighbors(self, column, row):
        """Return valid horizontal and vertical neighbors."""
        neighbors = []
        directions = ((0, -1), (0, 1), (-1, 0), (1, 0))

        for column_change, row_change in directions:
            neighbor_column = column + column_change
            neighbor_row = row + row_change

            if (
                0 <= neighbor_column < self.width
                and 0 <= neighbor_row < self.height
            ):
                neighbors.append((neighbor_column, neighbor_row))

        return neighbors

    def territory(self, x, y):  # pylint: disable=disallowed-name
        """Find the owner and territory containing a coordinate."""
        column = x
        row = y

        if not (0 <= column < self.width and 0 <= row < self.height):
            raise ValueError("Invalid coordinate")

        if self.board[row][column] != " ":
            return NONE, set()

        territory = set()
        stack = [(column, row)]
        borders = set()

        while stack:
            current_column, current_row = stack.pop()

            if (current_column, current_row) in territory:
                continue

            territory.add((current_column, current_row))

            for neighbor_column, neighbor_row in self._get_neighbors(
                current_column, current_row
            ):
                cell = self.board[neighbor_row][neighbor_column]

                if cell == " ":
                    if (neighbor_column, neighbor_row) not in territory:
                        stack.append((neighbor_column, neighbor_row))
                else:
                    borders.add(cell)

        owner = borders.pop() if len(borders) == 1 else NONE

        return owner, territory

    def territories(self):
        """Find all territories of the whole board."""
        result = {
            BLACK: set(),
            WHITE: set(),
            NONE: set()
        }

        visited = set()

        for row in range(self.height):
            for column in range(self.width):
                if (
                    self.board[row][column] == " "
                    and (column, row) not in visited
                ):
                    owner, territory = self.territory(column, row)
                    result[owner].update(territory)
                    visited.update(territory)

        return result
