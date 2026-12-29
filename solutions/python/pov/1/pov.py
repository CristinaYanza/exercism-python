"""Reorient a tree from the point of view of a selected node."""

from collections import deque
from json import dumps


class Tree:
    """Represent a tree and allow it to be reoriented."""

    def __init__(self, label, children=None):
        """Initialize a node with a label and its children."""
        self.label = label
        self.children = children if children is not None else []

    def __dict__(self):
        """Return the tree as a nested dictionary."""
        return {self.label: [child.__dict__() for child in sorted(self.children)]}

    def __str__(self, indent=None):
        """Return the tree as a JSON string."""
        return dumps(self.__dict__(), indent=indent)

    def __lt__(self, other):
        """Compare trees using their labels."""
        return self.label < other.label

    def __eq__(self, other):
        """Check whether two trees have the same structure."""
        return self.__dict__() == other.__dict__()

    def _build_connections(self):
        """Build an undirected graph from the tree."""
        connections = {}
        pending = [(self, None)]
        visited = set()

        while pending:
            current, parent = pending.pop()

            if id(current) in visited or current.label in connections:
                raise ValueError("Tree could not be reoriented")

            visited.add(id(current))
            connections[current.label] = set()

            if parent is not None:
                connections[current.label].add(parent)
                connections[parent].add(current.label)

            for child in current.children:
                pending.append((child, current.label))

        return connections

    def _create_tree(self, label, parent, connections):
        """Create a new tree starting from the selected label."""
        children = [
            self._create_tree(child, label, connections)
            for child in sorted(connections[label])
            if child != parent
        ]

        return Tree(label, children)

    def from_pov(self, from_node):
        """Return a new tree rooted at the selected node."""
        connections = self._build_connections()

        if from_node not in connections:
            raise ValueError("Tree could not be reoriented")

        return self._create_tree(from_node, None, connections)

    def path_to(self, from_node, to_node):
        """Return the shortest path between two nodes."""
        connections = self._build_connections()

        if from_node not in connections:
            raise ValueError("Tree could not be reoriented")

        if to_node not in connections:
            raise ValueError("No path found")

        pending = deque([(from_node, [from_node])])
        visited = {from_node}

        while pending:
            current, path = pending.popleft()

            if current == to_node:
                return path

            for neighbor in sorted(connections[current]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    pending.append((neighbor, path + [neighbor]))

        raise ValueError("No path found")