"""Implement a doubly linked list."""


class Node:
    """Represent a node in a doubly linked list."""

    def __init__(self, value, succeeding=None, previous=None):
        self.value = value
        self.succeeding = succeeding
        self.previous = previous

    def __repr__(self):
        """Return a string representation of the node."""
        return f"Node({self.value})"

    def __str__(self):
        """Return the node value as a string."""
        return str(self.value)


class LinkedList:
    """Represent a doubly linked list of values."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.length = 0

    def push(self, value):
        """Add a node to the end of the list."""
        node = Node(value, previous=self.tail)

        if self.tail is None:
            self.head = node
        else:
            self.tail.succeeding = node

        self.tail = node
        self.length += 1

    def pop(self):
        """Remove and return the last node's value."""
        if self.length == 0:
            raise IndexError("List is empty")

        value = self.tail.value
        self.tail = self.tail.previous

        if self.tail is None:
            self.head = None
        else:
            self.tail.succeeding = None

        self.length -= 1
        return value

    def shift(self):
        """Remove and return the first node's value."""
        if self.length == 0:
            raise IndexError("List is empty")

        value = self.head.value
        self.head = self.head.succeeding

        if self.head is None:
            self.tail = None
        else:
            self.head.previous = None

        self.length -= 1
        return value

    def unshift(self, value):
        """Add a node to the beginning of the list."""
        node = Node(value, succeeding=self.head)

        if self.head is None:
            self.tail = node
        else:
            self.head.previous = node

        self.head = node
        self.length += 1

    def delete(self, value):
        """Delete the first node with the given value."""
        current = self.head

        while current is not None:
            if current.value == value:
                if current.previous is None:
                    self.head = current.succeeding
                else:
                    current.previous.succeeding = current.succeeding

                if current.succeeding is None:
                    self.tail = current.previous
                else:
                    current.succeeding.previous = current.previous

                self.length -= 1
                return

            current = current.succeeding

        raise ValueError("Value not found")

    def __len__(self):
        """Return the number of nodes in the list."""
        return self.length

    def __iter__(self):
        """Iterate over the values in the list."""
        current = self.head

        while current is not None:
            yield current.value
            current = current.succeeding