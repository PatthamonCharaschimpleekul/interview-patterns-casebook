"""Your attempt. Check it with: pytest --mine chapters/14_binary_tree"""


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def height(node):
    """Number of nodes on the longest path down from this node."""
    raise NotImplementedError


def longest_trip(root):
    """Number of segments on the longest path between any two nodes."""
    raise NotImplementedError


def is_search_tree(root):
    """True if everything left of a node is smaller and everything right is larger."""
    raise NotImplementedError


def levels(root):
    """The values row by row, each row from left to right."""
    raise NotImplementedError
