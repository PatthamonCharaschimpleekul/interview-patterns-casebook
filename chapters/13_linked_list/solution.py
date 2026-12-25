class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def brute_force(head):
    node = head
    steps = 0
    while node:
        earlier = head
        for _ in range(steps):
            if earlier is node:
                return node
            earlier = earlier.next
        node = node.next
        steps += 1
    return None


def loop_start(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None
    slow = head
    while slow is not fast:
        slow = slow.next
        fast = fast.next
    return slow


def reverse_list(head):
    done = None
    while head:
        rest = head.next
        head.next = done
        done = head
        head = rest
    return done


def merge_sorted(a, b):
    dummy = tail = Node(None)
    while a and b:
        if a.value <= b.value:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next
