"""Calculate the score of a bowling game."""


class BowlingGame:
    """Track bowling rolls and calculate the final score."""

    def __init__(self):
        """Initialize an empty bowling game."""
        self.rolls = []

    @staticmethod
    def _validate_pins(pins):
        """Validate the number of pins."""
        if not isinstance(pins, int) or isinstance(pins, bool):
            raise ValueError("pins must be an integer")

        if not 0 <= pins <= 10:
            raise ValueError("pins must be between 0 and 10")

    def _tenth_frame_start(self):
        """Find the position where the tenth frame begins."""
        position = 0
        frames_completed = 0

        while frames_completed < 9 and position < len(self.rolls):
            if self.rolls[position] == 10:
                position += 1
            elif position + 1 < len(self.rolls):
                position += 2
            else:
                break

            frames_completed += 1

        return position

    @staticmethod
    def _validate_tenth_roll(pins, tenth_rolls):
        """Validate a roll in the tenth frame."""
        roll_count = len(tenth_rolls)

        if roll_count == 0:
            return

        first = tenth_rolls[0]

        if roll_count == 1:
            if first != 10 and first + pins > 10:
                raise ValueError("pin count exceeds pins remaining")
            return

        if roll_count == 2:
            second = tenth_rolls[1]

            if first == 10:
                if second != 10 and second + pins > 10:
                    raise ValueError("pin count exceeds pins remaining")
                return

            if first + second == 10:
                return

            raise ValueError("cannot roll after an open tenth frame")

        raise ValueError("game is already complete")

    def roll(self, pins):
        """Record a roll and validate the number of pins."""
        self._validate_pins(pins)

        position = self._tenth_frame_start()

        if position < len(self.rolls):
            if position + 1 == len(self.rolls):
                first = self.rolls[position]

                if first != 10:
                    if first + pins > 10:
                        raise ValueError("pin count exceeds pins remaining")

                    self.rolls.append(pins)
                    return

        tenth_rolls = self.rolls[position:]
        self._validate_tenth_roll(pins, tenth_rolls)
        self.rolls.append(pins)

    def _score_frame(self, position):
        """Calculate the score of one of the first nine frames."""
        first = self.rolls[position]

        if first == 10:
            if position + 2 >= len(self.rolls):
                raise ValueError("game is not complete")

            frame_score = 10 + self.rolls[position + 1]
            frame_score += self.rolls[position + 2]
            return frame_score, position + 1

        if position + 1 >= len(self.rolls):
            raise ValueError("game is not complete")

        second = self.rolls[position + 1]
        frame_score = first + second

        if frame_score == 10:
            if position + 2 >= len(self.rolls):
                raise ValueError("game is not complete")

            frame_score += self.rolls[position + 2]

        return frame_score, position + 2

    def _score_first_nine_frames(self):
        """Calculate the score of the first nine frames."""
        total = 0
        position = 0
        frames_completed = 0

        while frames_completed < 9:
            if position >= len(self.rolls):
                raise ValueError("game is not complete")

            frame_score, position = self._score_frame(position)
            total += frame_score
            frames_completed += 1

        return total, position

    def _score_tenth_frame(self, position):
        """Calculate the score of the tenth frame."""
        tenth_rolls = self.rolls[position:]

        if len(tenth_rolls) < 2:
            raise ValueError("game is not complete")

        first = tenth_rolls[0]
        second = tenth_rolls[1]

        if first == 10 or first + second == 10:
            if len(tenth_rolls) != 3:
                raise ValueError("game is not complete")
        elif len(tenth_rolls) != 2:
            raise ValueError("invalid fill balls")

        return sum(tenth_rolls)

    def score(self):
        """Calculate and return the final score."""
        if not self.rolls:
            raise ValueError("cannot score an unstarted game")

        total, position = self._score_first_nine_frames()
        total += self._score_tenth_frame(position)

        return total
