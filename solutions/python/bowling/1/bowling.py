"""Calculate the score of a bowling game."""


class BowlingGame:
    """Track bowling rolls and calculate the final score."""

    def __init__(self):
        """Initialize an empty bowling game."""
        self.rolls = []

    def roll(self, pins):
        """Record a roll and validate the number of pins."""
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("pins must be an integer")

        if pins < 0 or pins > 10:
            raise ValueError("pins must be between 0 and 10")

        index = 0

        for _ in range(9):
            if index >= len(self.rolls):
                break

            if self.rolls[index] == 10:
                index += 1
            elif index + 1 < len(self.rolls):
                index += 2
            else:
                if self.rolls[index] + pins > 10:
                    raise ValueError("pin count exceeds pins remaining")
                self.rolls.append(pins)
                return

        tenth_rolls = self.rolls[index:]

        if len(tenth_rolls) == 0:
            self.rolls.append(pins)
            return

        if len(tenth_rolls) == 1:
            first = tenth_rolls[0]

            if first != 10 and first + pins > 10:
                raise ValueError("pin count exceeds pins remaining")

            self.rolls.append(pins)
            return

        if len(tenth_rolls) == 2:
            first, second = tenth_rolls

            if first == 10:
                if second != 10 and second + pins > 10:
                    raise ValueError("pin count exceeds pins remaining")
            elif first + second == 10:
                pass
            else:
                raise ValueError("cannot roll after an open tenth frame")

            self.rolls.append(pins)
            return

        raise ValueError("game is already complete")

    def score(self):
        """Calculate and return the final score."""
        if not self.rolls:
            raise ValueError("cannot score an unstarted game")

        total = 0
        index = 0

        for _ in range(9):
            if index >= len(self.rolls):
                raise ValueError("game is not complete")

            first = self.rolls[index]

            if first == 10:
                if index + 2 >= len(self.rolls):
                    raise ValueError("game is not complete")

                total += 10 + self.rolls[index + 1] + self.rolls[index + 2]
                index += 1

            else:
                if index + 1 >= len(self.rolls):
                    raise ValueError("game is not complete")

                second = self.rolls[index + 1]
                frame_score = first + second

                total += frame_score

                if frame_score == 10:
                    if index + 2 >= len(self.rolls):
                        raise ValueError("game is not complete")

                    total += self.rolls[index + 2]

                index += 2

        tenth_rolls = self.rolls[index:]

        if len(tenth_rolls) < 2:
            raise ValueError("game is not complete")

        first = tenth_rolls[0]
        second = tenth_rolls[1]

        if first == 10:
            if len(tenth_rolls) != 3:
                raise ValueError("game is not complete")

            if second != 10 and second + tenth_rolls[2] > 10:
                raise ValueError("invalid fill balls")

        elif first + second == 10:
            if len(tenth_rolls) != 3:
                raise ValueError("game is not complete")

        elif len(tenth_rolls) != 2:
            raise ValueError("invalid fill balls")

        total += sum(tenth_rolls)

        return total