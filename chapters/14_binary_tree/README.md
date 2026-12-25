# 14 · Binary trees: decide what each node reports

## The case

A mountain railway branches like a tree: every station has at most two lines leading further out. The operator wants to advertise the **longest possible trip** between any two stations, counted in segments, without using a segment twice.

```
          A
         /
        B
       / \
      C   F
     /     \
    D       G
   /         \
  E           H          longest trip: E-D-C-B-F-G-H, 6 segments
```

The longest trip does **not** pass through the top station `A`. That is the trap in this question.

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
```

## Start with the obvious solution

Every trip has a highest station, where it stops climbing and starts descending. For a given highest station, the longest trip goes as deep as possible on the left and as deep as possible on the right.

```python
def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))
```

```python
def brute_force(root):
    if root is None:
        return 0
    through_here = height(root.left) + height(root.right)
    return max(through_here, brute_force(root.left), brute_force(root.right))
```

Correct, but `height` walks the whole subtree, and we call it again for every station. On a single long line that is `n + (n-1) + (n-2) + ...`, so O(n²).

## The insight

`height(root)` already computes the height of *every* node below it, and then throws those numbers away. We can use them on the way back up.

The key is to separate two things:

- What a node **reports to its parent**: how deep it goes, along *one* side. A trip that continues upwards cannot use both sides.
- What a node **records for the answer**: left depth + right depth, a trip that turns around here.

These are different numbers. Most tree questions that feel hard become easy once you write down both sentences.

## Watch it run

Children report before their parent, so the order runs from the bottom up:

| station | left depth | right depth | trip turning here | best so far | reports to parent |
|---|---|---|---|---|---|
| E | 0 | 0 | 0 | 0 | 1 |
| D | 1 | 0 | 1 | 1 | 2 |
| C | 2 | 0 | 2 | 2 | 3 |
| H | 0 | 0 | 0 | 2 | 1 |
| G | 0 | 1 | 1 | 2 | 2 |
| F | 0 | 2 | 2 | 2 | 3 |
| B | 3 | 3 | 6 | 6 | 4 |
| A | 4 | 0 | 4 | 6 | 5 |

## The code

```python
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
```

`nonlocal best` lets the inner function change the variable of the outer one. Without it, Python would create a new local `best` and complain that it was used before being set.

## Why it is correct

By induction on the size of the subtree: `depth(node)` returns the number of stations on the longest path down from `node`. For an empty subtree it is 0. Otherwise the path goes to the deeper child, plus one for the node itself.

The deepest path in the left subtree has `left` stations, so reaching its end from `node` takes `left` segments. So `left + right` is the longest trip turning at `node`. Every trip turns at exactly one node, and we take the maximum over all of them.

## The recipe

For almost any tree question, answer three things:

1. What does an **empty** tree return?
2. If both children already gave me **correct** answers, how do I combine them?
3. Is what I report upwards the same as what is asked? If not, record the answer on the side.

Trust step 2. Do not try to follow the recursion in your head all the way down.

| Order | Visit | Good for |
|---|---|---|
| Pre-order | node, left, right | copying, passing information **down** |
| In-order | left, node, right | search trees, gives sorted order |
| Post-order | left, right, node | collecting information **up**, as here |
| Level order | row by row | nearest, per-level answers, uses a [queue](../09_bfs) |

## Cost

`h` is the height of the tree: about log₂ n when balanced and `n` for a single line.

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n · h), O(n²) at worst | O(h) |
| Report and record | O(n) | O(h) for the call stack |

The first two rows use a single line, the worst case. The last uses a balanced tree, because a line of 100,000 would exceed Python's recursion limit:

| n | brute force | pattern |
|---:|---:|---:|
| 200 | 1.04 ms | 0.02 ms |
| 800 | 25.20 ms | 0.11 ms |
| 100,000 | not run | 9.77 ms |

## Traps

1. **Assuming the answer passes through the root.**
2. **Counting stations or segments?** They differ by one. Check with a single station: 0 segments.
3. **Recursion limit.** Python allows about 1,000 nested calls. If the tree can be a long line, mention it, and offer an explicit stack.
4. **Checking a search tree only against its children.** See Drill A.

## How to recognise it

You are given a `root`. Decide the direction in which information flows: down from the ancestors (extra parameters) or up from the children (return values).

## Say it in the interview

> "Each trip turns at one highest node, and its length is the left depth plus the right depth. Computing depths separately for each node repeats work, so I do one post-order pass: each call returns its depth to the parent and updates the best sum on the side. Linear time, and memory proportional to the height."

## Drills

Run `pytest --mine chapters/14_binary_tree`.

**Drill A, `is_search_tree(root)`:** in a search tree, *everything* to the left of a node is smaller and everything to the right is larger. Is this one?

<details><summary>Hint</summary>

Try `5` with a left child `3`, whose right child is `6`. Each parent and child look fine. What went wrong, and who could have noticed?
</details>

<details><summary>Solution</summary>

The `6` breaks a promise made by its *grandparent*. So information must flow **down**: each node receives the range it has to stay within, and passes a narrower one to its children.

```python
def is_search_tree(root):
    def valid(node, low, high):
        if node is None:
            return True
        if not low < node.value < high:
            return False
        return valid(node.left, low, node.value) and valid(node.right, node.value, high)

    return valid(root, float("-inf"), float("inf"))
```
</details>

**Drill B, `levels(root)`:** return the values row by row, each row from left to right.

<details><summary>Hint</summary>

It is BFS. How do you know where one row ends and the next begins?
</details>

<details><summary>Solution</summary>

At the start of each round, the queue holds exactly one complete row. `range(len(queue))` is evaluated once, before the children are added, so the round handles only that row.

```python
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
```
</details>

---

[Contents](../../README.md) · Next: [15_union_find](../15_union_find)
