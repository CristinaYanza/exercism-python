"""Module for a clock that handles time without dates."""


class Clock:
    """Represent a 24-hour clock."""

    def __init__(self, hour, minute):
        """Initialize the clock and normalize the time."""
        total_minutes = (hour * 60 + minute) % 1440
        self.hour, self.minute = divmod(total_minutes, 60)

    def __repr__(self):
        """Return a string that recreates the clock."""
        return f"Clock({self.hour}, {self.minute})"

    def __str__(self):
        """Return the time in HH:MM format."""
        return f"{self.hour:02d}:{self.minute:02d}"

    def __eq__(self, other):
        """Check whether two clocks represent the same time."""
        if not isinstance(other, Clock):
            return NotImplemented

        return self.hour == other.hour and self.minute == other.minute

    def __hash__(self):
        """Return a hash based on the clock time."""
        return hash((self.hour, self.minute))

    def __add__(self, minutes):
        """Return a new clock after adding minutes."""
        return Clock(self.hour, self.minute + minutes)

    def __sub__(self, minutes):
        """Return a new clock after subtracting minutes."""
        return Clock(self.hour, self.minute - minutes)