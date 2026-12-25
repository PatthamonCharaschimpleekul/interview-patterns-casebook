from collections import deque


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def brute_force(root):
    if root is None:
        return 0
    through_here = height(root.left) + height(root.right)
    return max(through_here, brute_force(root.left), brute_force(root.right))


def longest_trip(root):
    best = 0

    def depth(node):
        nonlocal best
        if node is None:
            return 0
        left = depth(node.left)
        right = depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best


def is_search_tree(root):
    def valid(node, low, high):
        if node is None:
            return True
        if not low < node.value < high:
            return False
        return valid(node.left, low, node.value) and valid(node.right, node.value, high)

    return valid(root, float("-inf"), float("inf"))


def levels(root):
    result = []
    queue = deque([root] if root else [])
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result
