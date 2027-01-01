"""Implement a stopwatch that records individual lap times."""


class Stopwatch:
    """Represent a stopwatch with lap timing functionality."""

    def __init__(self, clock):
        """Initialize the stopwatch with a clock function."""
        self.clock = clock
        self._state = "ready"
        self._start_time = None
        self._current_lap = 0
        self._previous_laps = []

    def _format_time(self, seconds):
        """Convert seconds into HH:MM:SS format."""
        total_seconds = int(seconds)

        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        remaining_seconds = total_seconds % 60

        return (
            f"{hours:02d}:{minutes:02d}:{remaining_seconds:02d}"
        )

    @property
    def state(self):
        """Return the current state of the stopwatch."""
        return self._state

    @property
    def current_lap(self):
        """Return the elapsed time of the current lap."""
        elapsed = self._current_lap

        if self._state == "running":
            elapsed += self.clock() - self._start_time

        return self._format_time(elapsed)

    @property
    def previous_laps(self):
        """Return the times of all completed laps."""
        return [
            self._format_time(lap)
            for lap in self._previous_laps
        ]

    @property
    def total(self):
        """Return the total elapsed time."""
        total_seconds = sum(self._previous_laps)
        total_seconds += self._current_lap

        if self._state == "running":
            total_seconds += self.clock() - self._start_time

        return self._format_time(total_seconds)

    def start(self):
        """Start or resume the stopwatch."""
        if self._state == "running":
            raise RuntimeError(
                "cannot start an already running stopwatch"
            )

        self._start_time = self.clock()
        self._state = "running"

    def stop(self):
        """Stop the stopwatch and save the elapsed time."""
        if self._state != "running":
            raise RuntimeError(
                "cannot stop a stopwatch that is not running"
            )

        self._current_lap += self.clock() - self._start_time
        self._start_time = None
        self._state = "stopped"

    def lap(self):
        """Record the current lap and start a new one."""
        if self._state != "running":
            raise RuntimeError(
                "cannot lap a stopwatch that is not running"
            )

        elapsed = self.clock() - self._start_time
        self._current_lap += elapsed

        self._previous_laps.append(self._current_lap)

        self._current_lap = 0
        self._start_time = self.clock()

    def reset(self):
        """Reset the stopwatch and clear all recorded laps."""
        if self._state != "stopped":
            raise RuntimeError(
                "cannot reset a stopwatch that is not stopped"
            )

        self._state = "ready"
        self._start_time = None
        self._current_lap = 0
        self._previous_laps = []