"""Word guessing game to save the cow."""

from enum import Enum


class GameStatus(Enum):
    WIN = "win"
    LOSE = "lose"
    ONGOING = "ongoing"


class GameOverError(RuntimeError):
    """Raised when guessing after the game is over."""


class SaveTheCow:
    def __init__(self, word):
        self.word = word
        self.remaining_guesses = 9
        self.status = GameStatus.ONGOING
        self.guesses = []
        self.masked_word = "_" * len(word)

    def guess(self, char):
        if self.status != GameStatus.ONGOING:
            raise GameOverError(
                "You cannot guess after the game is over."
            )

        if char in self.guesses:
            self.remaining_guesses -= 1
        elif char not in self.word:
            self.remaining_guesses -= 1
        else:
            self.guesses.append(char)

        self.update_masked_word()
        self.update_status()

    def update_masked_word(self):
        self.masked_word = "".join(
            letter if letter in self.guesses else "_"
            for letter in self.word
        )

    def update_status(self):
        if self.masked_word == self.word:
            self.status = GameStatus.WIN
        elif self.remaining_guesses < 0:
            self.remaining_guesses = 0
            self.status = GameStatus.LOSE

    def get_masked_word(self):
        return self.masked_word

    def get_status(self):
        return self.status
