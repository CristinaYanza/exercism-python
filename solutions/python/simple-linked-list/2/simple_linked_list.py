"""Module for implementing a singly linked list."""


class EmptyListException(Exception):
    """Exception raised when the linked list is empty."""


class Node:
    """Represent a node in a linked list."""

    def __init__(self, value):
        """Initialize a node with a value and no next node."""
        self._value = value
        self._next = None

    def value(self):
        """Return the node's value."""
        return self._value

    def next(self):
        """Return the next node."""
        return self._next

    def set_next(self, node):
        """Set the next node."""
        self._next = node


class LinkedList:
    """Represent a singly linked list."""

    def __init__(self, values=None):
        """Initialize the linked list with optional values."""
        self._head = None
        self._length = 0

        if values:
            for value in values:
                self.push(value)

    def __iter__(self):
        """Iterate over the values in the linked list."""
        current = self._head

        while current is not None:
            yield current.value()
            current = current.next()

    def __len__(self):
        """Return the number of nodes in the linked list."""
        return self._length

    def head(self):
        """Return the first node or raise an exception."""
        if self._head is None:
            raise EmptyListException("The list is empty.")

        return self._head

    def push(self, value):
        """Add a new node at the beginning of the list."""
        new_node = Node(value)
        new_node.set_next(self._head)
        self._head = new_node
        self._length += 1

    def pop(self):
        """Remove and return the first node's value."""
        if self._head is None:
            raise EmptyListException("The list is empty.")

        value = self._head.value()
        self._head = self._head.next()
        self._length -= 1

        return value

    def reversed(self):
        """Return a new linked list with reversed values."""
        new_list = LinkedList()

        for value in self:
            new_list.push(value)

        return new_list