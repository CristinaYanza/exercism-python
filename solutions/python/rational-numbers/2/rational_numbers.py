"""Implement rational number arithmetic."""

from math import gcd


class Rational:
    """Represent a rational number in its simplest form."""

    def __init__(self, numer, denom):
        """Initialize and simplify the rational number."""
        common = gcd(numer, denom)

        numer //= common
        denom //= common

        if denom < 0:
            numer = -numer
            denom = -denom

        self.numer = numer
        self.denom = denom

    def __eq__(self, other):
        """Check whether two rational numbers are equal."""
        if not isinstance(other, Rational):
            return NotImplemented

        return self.numer == other.numer and self.denom == other.denom

    def __hash__(self):
        """Return the hash of the rational number."""
        return hash((self.numer, self.denom))

    def __repr__(self):
        """Return the rational number as a string."""
        return f'{self.numer}/{self.denom}'

    def __add__(self, other):
        """Add two rational numbers."""
        numer = self.numer * other.denom + other.numer * self.denom
        denom = self.denom * other.denom
        return Rational(numer, denom)

    def __sub__(self, other):
        """Subtract two rational numbers."""
        numer = self.numer * other.denom - other.numer * self.denom
        denom = self.denom * other.denom
        return Rational(numer, denom)

    def __mul__(self, other):
        """Multiply two rational numbers."""
        numer = self.numer * other.numer
        denom = self.denom * other.denom
        return Rational(numer, denom)

    def __truediv__(self, other):
        """Divide two rational numbers."""
        numer = self.numer * other.denom
        denom = self.denom * other.numer
        return Rational(numer, denom)

    def __abs__(self):
        """Return the absolute value of the rational number."""
        return Rational(abs(self.numer), abs(self.denom))

    def __pow__(self, power):
        """Raise the rational number to an integer or real power."""
        if isinstance(power, int):
            if power >= 0:
                return Rational(
                    self.numer ** power,
                    self.denom ** power
                )

            return Rational(
                self.denom ** abs(power),
                self.numer ** abs(power)
            )

        return (self.numer / self.denom) ** power

    def __rpow__(self, base):
        """Raise a real number to a rational power."""
        return base ** (self.numer / self.denom)