"""Implement arithmetic operations for complex numbers."""

import math


class ComplexNumber:
    """Represent a complex number with real and imaginary parts."""

    __hash__ = None

    def __init__(self, real, imaginary):
        """Initialize a complex number."""
        self.real = real
        self.imaginary = imaginary

    def __eq__(self, other):
        """Check whether two complex numbers are equal."""
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        if not isinstance(other, ComplexNumber):
            return NotImplemented

        return (
            self.real == other.real
            and self.imaginary == other.imaginary
        )

    def __add__(self, other):
        """Add two complex numbers."""
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        if not isinstance(other, ComplexNumber):
            return NotImplemented

        return ComplexNumber(
            self.real + other.real,
            self.imaginary + other.imaginary
        )

    def __radd__(self, other):
        """Support addition with a real number on the left."""
        return self + other

    def __mul__(self, other):
        """Multiply two complex numbers."""
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        if not isinstance(other, ComplexNumber):
            return NotImplemented

        real = (
            self.real * other.real
            - self.imaginary * other.imaginary
        )
        imaginary = (
            self.real * other.imaginary
            + self.imaginary * other.real
        )

        return ComplexNumber(real, imaginary)

    def __rmul__(self, other):
        """Support multiplication with a real number on the left."""
        return self * other

    def __sub__(self, other):
        """Subtract two complex numbers."""
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        if not isinstance(other, ComplexNumber):
            return NotImplemented

        return ComplexNumber(
            self.real - other.real,
            self.imaginary - other.imaginary
        )

    def __rsub__(self, other):
        """Support subtraction with a real number on the left."""
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
            return other - self

        return NotImplemented

    def __truediv__(self, other):
        """Divide two complex numbers."""
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)

        if not isinstance(other, ComplexNumber):
            return NotImplemented

        denominator = (
            other.real ** 2 + other.imaginary ** 2
        )

        real = (
            self.real * other.real
            + self.imaginary * other.imaginary
        ) / denominator

        imaginary = (
            self.imaginary * other.real
            - self.real * other.imaginary
        ) / denominator

        return ComplexNumber(real, imaginary)

    def __rtruediv__(self, other):
        """Support division with a real number on the left."""
        if isinstance(other, (int, float)):
            other = ComplexNumber(other, 0)
            return other / self

        return NotImplemented

    def __abs__(self):
        """Return the absolute value of the complex number."""
        return math.sqrt(
            self.real ** 2 + self.imaginary ** 2
        )

    def conjugate(self):
        """Return the conjugate of the complex number."""
        return ComplexNumber(self.real, -self.imaginary)

    def exp(self):
        """Return the exponential of the complex number."""
        magnitude = math.exp(self.real)

        return ComplexNumber(
            magnitude * math.cos(self.imaginary),
            magnitude * math.sin(self.imaginary)
        )
