"""Implement a custom set of unique elements."""


class CustomSet:
    """Represent a collection of unique elements."""

    __hash__ = None

    def __init__(self, elements=None):
        """Initialize the custom set without duplicate elements."""
        self.elements = []

        if elements is not None:
            for element in elements:
                self.add(element)

    def isempty(self):
        """Return whether the custom set is empty."""
        return len(self.elements) == 0

    def __contains__(self, element):
        """Check whether an element belongs to the custom set."""
        return element in self.elements

    def issubset(self, other):
        """Check whether all elements belong to another set."""
        return all(element in other for element in self.elements)

    def isdisjoint(self, other):
        """Check whether two sets have no common elements."""
        return all(element not in other for element in self.elements)

    def __eq__(self, other):
        """Check whether two custom sets contain the same elements."""
        if not isinstance(other, CustomSet):
            return NotImplemented

        return (
            self.issubset(other)
            and other.issubset(self)
        )

    def add(self, element):
        """Add an element if it is not already present."""
        if element not in self.elements:
            self.elements.append(element)

    def intersection(self, other):
        """Return a set containing the common elements."""
        return CustomSet(
            element for element in self.elements if element in other
        )

    def __sub__(self, other):
        """Return the elements that exist only in this set."""
        return CustomSet(
            element for element in self.elements if element not in other
        )

    def __add__(self, other):
        """Return the union of two custom sets."""
        result = CustomSet(self.elements)

        for element in other.elements:
            result.add(element)

        return result