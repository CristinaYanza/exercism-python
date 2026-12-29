"""Build graph structures using a simple DOT-like DSL."""

NODE, EDGE, ATTR = range(3)


# pylint: disable=too-few-public-methods
class Node:
    """Represent a graph node."""

    __hash__ = None

    def __init__(self, name, attrs):
        """Initialize a node with its name and attributes."""
        self.name = name
        self.attrs = attrs

    def __eq__(self, other):
        """Compare two nodes."""
        if not isinstance(other, Node):
            return NotImplemented
        return self.name == other.name and self.attrs == other.attrs


# pylint: disable=too-few-public-methods
class Edge:
    """Represent a connection between two graph nodes."""

    __hash__ = None

    def __init__(self, src, dst, attrs):
        """Initialize an edge with its source, destination and attributes."""
        self.src = src
        self.dst = dst
        self.attrs = attrs

    def __eq__(self, other):
        """Compare two edges."""
        if not isinstance(other, Edge):
            return NotImplemented
        return (
            self.src == other.src
            and self.dst == other.dst
            and self.attrs == other.attrs
        )


# pylint: disable=too-few-public-methods
class Graph:
    """Represent a graph containing nodes, edges and attributes."""

    def __init__(self, data=None):
        """Initialize the graph from a list of tuples."""
        self.nodes = []
        self.edges = []
        self.attrs = {}

        if data is None:
            return

        if not isinstance(data, list):
            raise TypeError("Graph data malformed")

        for item in data:
            if not isinstance(item, tuple) or len(item) < 2:
                raise TypeError("Graph item incomplete")

            item_type = item[0]

            if item_type == NODE:
                self._add_node(item)

            elif item_type == EDGE:
                self._add_edge(item)

            elif item_type == ATTR:
                self._add_attribute(item)

            else:
                raise ValueError("Unknown item")

    def _add_node(self, item):
        """Validate and add a node to the graph."""
        if (
            len(item) != 3
            or not isinstance(item[1], str)
            or not isinstance(item[2], dict)
        ):
            raise ValueError("Node is malformed")

        self.nodes.append(Node(item[1], item[2]))

    def _add_edge(self, item):
        """Validate and add an edge to the graph."""
        if (
            len(item) != 4
            or not isinstance(item[1], str)
            or not isinstance(item[2], str)
            or not isinstance(item[3], dict)
        ):
            raise ValueError("Edge is malformed")

        self.edges.append(Edge(item[1], item[2], item[3]))

    def _add_attribute(self, item):
        """Validate and add a graph attribute."""
        if (
            len(item) != 3
            or not isinstance(item[1], str)
            or not isinstance(item[2], str)
        ):
            raise ValueError("Attribute is malformed")

        self.attrs[item[1]] = item[2]
