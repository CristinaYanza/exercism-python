"""Module for determining the winner of a Connect game."""


class ConnectGame:
    """Represent a Connect game board."""

    def __init__(self, board):
        """Initialize the board."""
        self.board = [row.split() for row in board.splitlines()]
        self.rows = len(self.board)
        self.cols = len(self.board[0]) if self.rows else 0

    def get_winner(self):
        """Return the winning player or an empty string if there is no winner."""

        def search(player, positions, visited):
            """Search for a connected path to the opposite side."""
            while positions:
                row, col = positions.pop()

                if (row, col) in visited:
                    continue

                visited.add((row, col))

                if player == "O" and row == self.rows - 1:
                    return True

                if player == "X" and col == self.cols - 1:
                    return True

                neighbors = [
                    (row - 1, col),
                    (row + 1, col),
                    (row, col - 1),
                    (row, col + 1),
                    (row - 1, col + 1),
                    (row + 1, col - 1)
                ]

                for r, c in neighbors:
                    if (
                        0 <= r < self.rows
                        and 0 <= c < self.cols
                        and self.board[r][c] == player
                        and (r, c) not in visited
                    ):
                        positions.append((r, c))

            return False

        if not self.board or not self.cols:
            return ""

        visited = set()

        for col in range(self.cols):
            if self.board[0][col] == "O":
                if search("O", [(0, col)], visited):
                    return "O"

        visited = set()

        for row in range(self.rows):
            if self.board[row][0] == "X":
                if search("X", [(row, 0)], visited):
                    return "X"

        return ""