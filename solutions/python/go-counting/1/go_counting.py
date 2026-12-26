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

    def _get_neighbors(self, x, y):
        """Return valid horizontal and vertical neighbors."""
        neighbors = []

        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
            nx = x + dx
            ny = y + dy

            if 0 <= nx < self.width and 0 <= ny < self.height:
                neighbors.append((nx, ny))

        return neighbors

    def territory(self, x, y):
        """Find the owner and territory containing a coordinate."""
        if not (0 <= x < self.width and 0 <= y < self.height):
            raise ValueError("Invalid coordinate")

        if self.board[y][x] != " ":
            return NONE, set()

        territory = set()
        stack = [(x, y)]
        borders = set()

        while stack:
            current_x, current_y = stack.pop()

            if (current_x, current_y) in territory:
                continue

            territory.add((current_x, current_y))

            for nx, ny in self._get_neighbors(current_x, current_y):
                cell = self.board[ny][nx]

                if cell == " ":
                    if (nx, ny) not in territory:
                        stack.append((nx, ny))
                else:
                    borders.add(cell)

        if len(borders) == 1:
            owner = borders.pop()
        else:
            owner = NONE

        return owner, territory

    def territories(self):
        """Find all territories of the whole board."""
        result = {
            BLACK: set(),
            WHITE: set(),
            NONE: set()
        }

        visited = set()

        for y in range(self.height):
            for x in range(self.width):
                if self.board[y][x] == " " and (x, y) not in visited:
                    owner, territory = self.territory(x, y)
                    result[owner].update(territory)
                    visited.update(territory)

        return result
