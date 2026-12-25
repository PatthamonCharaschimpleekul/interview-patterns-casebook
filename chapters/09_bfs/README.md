# 09 · BFS: explore in rings

## The case

An airport floor is a grid. `S` is you, `E` is your gate, `#` is a wall and `.` is open floor. You move one cell up, down, left or right. What is the smallest number of moves to the gate? Return `-1` if it cannot be reached.

```
S . # .
. . # E      ->   6
. . . .
```

## Start with the obvious solution

Follow every possible route and keep the shortest.

```python
def brute_force(grid):
    if not grid:
        return -1
    rows, cols = len(grid), len(grid[0])
    best = [-1]

    def walk(r, c, moves, visited):
        if not (0 <= r < rows and 0 <= c < cols):
            return
        if grid[r][c] == "#" or (r, c) in visited:
            return
        if grid[r][c] == "E":
            if best[0] == -1 or moves < best[0]:
                best[0] = moves
            return
        for dr, dc in STEPS:
            walk(r + dr, c + dc, moves + 1, visited | {(r, c)})

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                walk(r, c, 0, frozenset())
    return best[0]
```

The number of routes explodes. On an open 5×5 grid there are 8,512 simple routes between opposite corners. On 7×7 there are over 575 million.

## The insight

Drop a stone in water. The ripple reaches everything 1 step away, then everything 2 steps away, then 3. **The first time it touches the gate is the shortest distance**, because every shorter distance has been checked already.

Breadth-first search is that ripple. It needs two tools:

- A **queue**, first in and first out, so nearer cells are always handled before farther ones.
- A **visited record**, so each cell is handled once. A second arrival can never be shorter than the first.

The grid is a graph in disguise. Cells are nodes, and neighbouring open cells are connected. The same code works for social networks, word puzzles and game states, wherever you can answer "what can I reach in one step?"

## Watch it run

The distance at which BFS reaches each cell:

```
0 1 # .
1 2 # 6
2 3 4 5
```

The gate `E` is the 6. The top-right cell stays unnumbered, because the search stops when it reaches the gate.

Read the 1s, then the 2s, then the 3s. Those are the rings.

## The code

```python
def fewest_moves(grid):
    if not grid:
        return -1
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    distance = {}
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                queue.append((r, c))
                distance[(r, c)] = 0
    while queue:
        r, c = queue.popleft()
        if grid[r][c] == "E":
            return distance[(r, c)]
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < rows and 0 <= nc < cols):
                continue
            if grid[nr][nc] == "#" or (nr, nc) in distance:
                continue
            distance[(nr, nc)] = distance[(r, c)] + 1
            queue.append((nr, nc))
    return -1
```

`distance` does two jobs: it stores the answer and marks cells as visited.

`deque` matters too. `list.pop(0)` shifts every remaining element and costs O(n) each time. `deque.popleft()` is O(1).

## Why it is correct

Claim: *cells leave the queue in order of distance, and each recorded distance is the shortest one.*

The queue starts with a cell at distance 0. Processing a cell at distance `d` only adds cells at `d + 1`, at the back. So the queue always holds some cells at `d` followed by some at `d + 1`, never out of order.

Now take a cell whose true distance is `d + 1`. It has a neighbour at true distance `d`. When the first such neighbour leaves the queue, our cell gets recorded with `d + 1`. Nothing could have recorded it earlier with less, because that would be a shorter route than the shortest.

## BFS or DFS?

| | BFS (queue) | DFS (stack or recursion) |
|---|---|---|
| Shape | Rings | One path to its end, then back up |
| Shortest path, equal step costs | **Yes** | No |
| Reachability, counting regions | Yes | Yes, often shorter to write |
| Steps with different costs | No, use Dijkstra | No |

## Cost

For a grid with `R` rows and `C` columns, each cell enters the queue at most once and looks at 4 neighbours.

| | Time | Extra memory |
|---|---|---|
| Brute force | exponential | O(R · C) |
| BFS | O(R · C) | O(R · C) |

Here `n` is the side of an open square grid, so the last row is a grid with 90,000 cells:

| n | brute force | pattern |
|---:|---:|---:|
| 4 | 1.36 ms | 0.02 ms |
| 5 | 114.97 ms | 0.02 ms |
| 300 | not run | 70.42 ms |

## Traps

1. **Marking visited when a cell leaves the queue.** By then its neighbours may have added it several more times, and the queue swells. Mark it **when you add it**.
2. **Negative indices.** Python accepts `grid[-1][0]` and quietly wraps to the last row. Check `0 <= r < rows` explicitly.
3. **Mixing up rows and columns.** Use `r, c`, never `x, y`.
4. **Recursive DFS on large grids.** Python stops at about 1,000 nested calls. Use an explicit stack, as in Drill B.

## How to recognise it

*Fewest moves / steps / transfers*, *shortest path* with equal costs, *spreading minute by minute*, *nearest exit*. If each step costs the same and you want the minimum, it is BFS.

## Say it in the interview

> "Each move costs the same, so BFS gives the shortest path. I'll use a deque and a distance map that also marks visited cells, and mark them when I enqueue. Each cell is processed once, so it's rows times columns in time and space."

## Drills

Run `pytest --mine chapters/09_bfs`.

**Drill A, `minutes_to_alert_all(grid)`:** `A` is an alerted staff member, `o` one who has not heard yet, `.` is empty. Every minute, alerted staff tell their direct neighbours. Return the minutes until everyone knows, or `-1` if someone never hears.

<details><summary>Hint</summary>

What if the ripple starts in several places at once?
</details>

<details><summary>Solution</summary>

Put **all** the starting points in the queue at minute 0. The rings then grow from every source together. This is *multi-source BFS*, and it costs no more than the ordinary kind. Counting who is still waiting tells us at the end whether anyone was unreachable.

```python
def minutes_to_alert_all(grid):
    waiting = sum(row.count("o") for row in grid)
    queue = deque()
    seen = set()
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == "A":
                queue.append((r, c, 0))
                seen.add((r, c))
    latest = 0
    while queue:
        r, c, minute = queue.popleft()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
                continue
            if grid[nr][nc] == "o" and (nr, nc) not in seen:
                seen.add((nr, nc))
                waiting -= 1
                latest = minute + 1
                queue.append((nr, nc, minute + 1))
    return latest if waiting == 0 else -1
```
</details>

**Drill B, `count_islands(grid)`:** `1` is land and `0` is water. Count the groups of land cells connected up, down, left or right.

<details><summary>Hint</summary>

When you step on land you have not seen before, you have found a new island. What should you do before continuing the scan?
</details>

<details><summary>Solution</summary>

Visit the whole island at once, so none of its cells is counted again. The order of visiting does not matter, so a simple stack is enough.

```python
def count_islands(grid):
    seen = set()
    islands = 0
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell != "1" or (r, c) in seen:
                continue
            islands += 1
            seen.add((r, c))
            stack = [(r, c)]
            while stack:
                cr, cc = stack.pop()
                for dr, dc in STEPS:
                    nr, nc = cr + dr, cc + dc
                    if not (0 <= nr < len(grid) and 0 <= nc < len(grid[0])):
                        continue
                    if grid[nr][nc] == "1" and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
    return islands
```
</details>

---

[Contents](../../README.md) · Next: [10_topological_sort](../10_topological_sort)
