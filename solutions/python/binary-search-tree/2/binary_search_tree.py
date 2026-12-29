"""Binary search tree implementation."""


class TreeNode:
    """Represent a node in a binary search tree."""

    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right

    def __str__(self):
        return (
            f"TreeNode(data={self.data}, "
            f"left={self.left}, right={self.right})"
        )

    def __repr__(self):
        """Return a readable representation of the node."""
        return self.__str__()


class BinarySearchTree:
    """Store numbers in a binary search tree."""

    def __init__(self, tree_data):
        self.root = None

        for number in tree_data:
            self.insert(number)

    def insert(self, number):
        """Insert a number into the tree."""
        if self.root is None:
            self.root = TreeNode(number)
            return

        current = self.root

        while True:
            if number <= current.data:
                if current.left is None:
                    current.left = TreeNode(number)
                    return

                current = current.left

            else:
                if current.right is None:
                    current.right = TreeNode(number)
                    return

                current = current.right

    def data(self):
        """Return the root node of the tree."""
        return self.root

    def sorted_data(self):
        """Return all tree values in ascending order."""
        result = []

        def traverse(node):
            if node is None:
                return

            traverse(node.left)
            result.append(node.data)
            traverse(node.right)

        traverse(self.root)

        return result
