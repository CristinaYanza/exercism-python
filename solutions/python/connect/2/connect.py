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
                current_row, current_col = positions.pop()

                if (current_row, current_col) in visited:
                    continue

                visited.add((current_row, current_col))

                if player == "O" and current_row == self.rows - 1:
                    return True

                if player == "X" and current_col == self.cols - 1:
                    return True

                neighbors = [
                    (current_row - 1, current_col),
                    (current_row + 1, current_col),
                    (current_row, current_col - 1),
                    (current_row, current_col + 1),
                    (current_row - 1, current_col + 1),
                    (current_row + 1, current_col - 1)
                ]

                for neighbor_row, neighbor_col in neighbors:
                    if (
                        0 <= neighbor_row < self.rows
                        and 0 <= neighbor_col < self.cols
                        and self.board[neighbor_row][neighbor_col] == player
                        and (neighbor_row, neighbor_col) not in visited
                    ):
                        positions.append((neighbor_row, neighbor_col))

            return False

        if not self.board or not self.cols:
            return ""

        visited = set()

        for col_index in range(self.cols):
            if self.board[0][col_index] == "O":
                if search("O", [(0, col_index)], visited):
                    return "O"

        visited = set()

        for row_index in range(self.rows):
            if self.board[row_index][0] == "X":
                if search("X", [(row_index, 0)], visited):
                    return "X"

        return ""