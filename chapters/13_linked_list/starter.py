"""Your attempt. Check it with: pytest --mine chapters/13_linked_list"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def loop_start(head):
    """The node where the loop begins, or None if the list ends."""
    raise NotImplementedError


def reverse_list(head):
    """Reverse the list in place and return the new first node."""
    raise NotImplementedError


def merge_sorted(a, b):
    """Merge two sorted lists by relinking their nodes."""
    raise NotImplementedError
