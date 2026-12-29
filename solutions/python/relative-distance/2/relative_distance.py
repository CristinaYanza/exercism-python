"""Calculate the degree of separation between family members."""

from collections import deque
from itertools import combinations


class RelativeDistance:
    """Find the shortest relationship between two people."""

    def __init__(self, family_tree):
        """Initialize the family tree."""
        self.family_tree = family_tree
        self.connections = {}
        self.build_connections()

    def build_connections(self):
        """Build connections between parents, children, and siblings."""
        for parent, children in self.family_tree.items():
            self.connections.setdefault(parent, set())

            for child in children:
                self.connections.setdefault(child, set())
                self.connections[parent].add(child)
                self.connections[child].add(parent)

            for first_sibling, second_sibling in combinations(children, 2):
                self.connections[first_sibling].add(second_sibling)
                self.connections[second_sibling].add(first_sibling)

    def degree_of_separation(self, person_a, person_b):
        """Return the shortest distance between two family members."""
        if person_a not in self.connections:
            raise ValueError("Person A not in family tree.")

        if person_b not in self.connections:
            raise ValueError("Person B not in family tree.")

        if person_a == person_b:
            return 0

        pending_people = deque([(person_a, 0)])
        visited = {person_a}

        while pending_people:
            current_person, distance = pending_people.popleft()

            for relative in self.connections[current_person]:
                if relative == person_b:
                    return distance + 1

                if relative not in visited:
                    visited.add(relative)
                    pending_people.append((relative, distance + 1))

        raise ValueError(
            "No connection between person A and person B."
        )
