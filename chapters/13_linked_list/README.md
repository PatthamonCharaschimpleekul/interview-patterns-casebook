# 13 · Linked lists: two speeds and careful pointers

## The case

A website moves its pages around and leaves redirects behind: page A sends you to B, B sends you to C, and so on. Someone made a mistake, and one page now redirects **back to an earlier one**, so browsers go round forever. Given the first page, return the page where the loop begins, or `None` if the chain ends normally.

```
A -> B -> C -> D -> E
          ^         |
          +---------+        loop starts at C
```

Each page is a node that knows only the next one:

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
```

This structure is a **linked list**. You cannot jump to position 7 or ask for its length. You can only follow `next`.

## Start with the obvious solution

For every page, walk again from the start and check whether we have already met it.

```python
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
```

Note `is`, not `==`. Two different pages may carry the same value, and the question is about the *same page*. This is O(n²).

You can do better at once: remember visited nodes in a set, as in [chapter 01](../01_hash_map). That gives O(n) time and O(n) memory, and it is a perfectly good answer. The usual follow-up is: *can you do it without extra memory?*

## The insight

Put two walkers on the chain. The **slow** one takes one step at a time, the **fast** one takes two.

- If the chain ends, the fast walker reaches the end. No loop.
- If there is a loop, both end up inside it. From then on, each move brings the fast walker exactly one step closer from behind. A gap that shrinks by one each time must reach zero. It cannot jump over the slow walker.

So they meet exactly when there is a loop. The surprise is the second half: put one walker back at the start, move **both one step at a time**, and they meet at the beginning of the loop.

## Why the second half works

Name three distances:

- `a`: steps from the start to the beginning of the loop
- `b`: steps from there to the meeting point
- `L`: the length of the loop

At the meeting, slow has walked `a + b`. Fast has walked twice that, and the difference must be a whole number of laps:

```
2(a + b) - (a + b) = a + b = k · L
so   a = k · L - b
```

Read the last line as instructions. From the meeting point, walking `a` steps means walking `k` laps minus `b`, which lands on the beginning of the loop. From the start, walking `a` steps lands there too. Both arrive after exactly `a` steps, and that is where they meet.

## Watch it run

| move | slow at | fast at |
|---|---|---|
| start | A | A |
| slow 1, fast 2 | B | C |
| slow 1, fast 2 | C | E |
| slow 1, fast 2 | D | D (meet) |
| slow back to start | A | D |
| both 1 | B | E |
| both 1 | C | C (**loop starts here**) |

## The code

```python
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
```

The `else` belongs to the `while`. It runs only when the loop condition becomes false, not when we `break`. If you find that unclear in an interview, use a flag instead.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Set of visited nodes | O(n) | O(n) |
| Two speeds | O(n) | O(1) |

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 7.59 ms | 0.02 ms |
| 4,000 | 127.49 ms | 0.06 ms |
| 100,000 | not run | 1.84 ms |

## Traps

1. **Checking `fast.next` before `fast`.** Write `while fast and fast.next`, in that order.
2. **Comparing values instead of nodes.** Use `is`.
3. **Losing the rest of the list.** Before you overwrite `node.next`, save it. This is the main bug in Drill A.
4. **Special cases for the first node.** A **dummy node** in front removes them. See Drill B.

## How to recognise it

The question hands you a `head`. Then: *cycle*, *middle*, *k-th from the end* → two walkers. *Reverse*, *reorder* → pointer surgery. *Merge*, *remove*, *insert* → dummy node. Always draw three boxes and arrows first.

The two-speed trick also works without a list, wherever each state leads to exactly one next state.

## Say it in the interview

> "A set of visited nodes gives linear time and memory. For constant memory I'll use two pointers at different speeds. In a loop the gap closes by one each step, so they must meet. Then I restart one from the head, move both one step at a time, and they meet at the loop's start."

## Drills

Run `pytest --mine chapters/13_linked_list`.

**Drill A, `reverse_list(head)`:** reverse the list in place and return the new first node. It is asked so often that you should be able to write it half asleep.

<details><summary>Hint</summary>

Keep two lists: the part already reversed and the part still to do. Move one node across per step.
</details>

<details><summary>Solution</summary>

Four lines: save the rest, point back, extend the finished part, move on. `done` is always a correctly reversed list of everything processed so far.

```python
def reverse_list(head):
    done = None
    while head:
        rest = head.next
        head.next = done
        done = head
        head = rest
    return done
```
</details>

**Drill B, `merge_sorted(a, b)`:** merge two sorted lists into one by relinking the nodes.

<details><summary>Hint</summary>

Which node comes first in the result? You do not know yet. What if there were always a node before it?
</details>

<details><summary>Solution</summary>

The dummy node gives `tail` something to attach to from the start. When one list runs out, the other is already sorted, so one assignment attaches all of it.

```python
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
```
</details>

---

[Contents](../../README.md) · Next: [14_binary_tree](../14_binary_tree)
