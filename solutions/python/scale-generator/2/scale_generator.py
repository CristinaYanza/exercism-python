"""Generates chromatic and interval-based musical scales."""


class Scale:
    """Represent a musical scale based on a tonic note."""

    def __init__(self, tonic):
        """Initialize the scale with its tonic."""
        self.tonic = tonic.capitalize()

        self.sharps = ["C", "G", "D", "A", "E", "B", "F#", "a",
                       "e", "b", "f#", "c#", "g#", "d#"]
        self.flats = ["F", "Bb", "Eb", "Ab", "Db", "Gb",
                      "d", "g", "c", "f", "bb", "eb"]

        self.sharp_notes = [
            "A", "A#", "B", "C", "C#", "D",
            "D#", "E", "F", "F#", "G", "G#"
        ]

        self.flat_notes = [
            "A", "Bb", "B", "C", "Db", "D",
            "Eb", "E", "F", "Gb", "G", "Ab"
        ]

        self.notes = self.flat_notes if tonic in self.flats else self.sharp_notes

        if tonic == "C":
            self.notes = self.sharp_notes

        self.start = self.notes.index(self.tonic)

    def chromatic(self):
        """Return the twelve notes of the chromatic scale."""
        return [
            self.notes[(self.start + note_index) % 12]
            for note_index in range(12)
        ]

    def interval(self, intervals):
        """Generate a scale using the specified intervals."""
        scale = [self.tonic]
        position = self.start

        for step in intervals:
            if step == "m":
                position += 1
            elif step == "M":
                position += 2
            elif step == "A":
                position += 3

            scale.append(self.notes[position % 12])

        return scale