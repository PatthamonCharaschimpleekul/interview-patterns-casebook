# 10 · Topological sort: order things with prerequisites

## The case

Preparing a trip has rules: get the passport before the visa, and the visa before the flight. Tasks are numbered `0` to `count - 1`, and each rule `(before, after)` says one task must come before another. Return an order that respects every rule, or `[]` if the rules contradict each other.

```
count = 5, rules = [(0, 2), (1, 2), (2, 3), (1, 4)]   ->   [0, 1, 2, 4, 3]
```

There may be several valid orders. Any of them is accepted.

## Start with the obvious solution

Try every order.

```python
def brute_force(count, rules):
    for order in permutations(range(count)):
        position = {task: i for i, task in enumerate(order)}
        if all(position[before] < position[after] for before, after in rules):
            return list(order)
    return []
```

With `n` tasks there are `n!` orders. For 10 tasks that is 3.6 million. For 20 it is about 2.4 × 10¹⁸.

## The insight

Do not search for the whole order. Ask only: **what can I do right now?** Any task with no unfinished prerequisites.

Do it and cross it off. That may free other tasks. Repeat.

We need two pieces of bookkeeping:

- `blockers[t]`: how many prerequisites of `t` are unfinished. This is called the *in-degree*.
- `unlocks[t]`: the tasks waiting for `t`.

When a task's blocker count reaches zero, it is ready. This method is known as **Kahn's algorithm**.

## Watch it run

| step | newly ready | blockers of tasks 0 to 4 | queue |
|---|---|---|---|
| start |  | `[0, 0, 2, 1, 1]` | 0, 1 |
| do 0 | none | `[0, 0, 1, 1, 1]` | 1 |
| do 1 | 2, 4 | `[0, 0, 0, 1, 0]` | 2, 4 |
| do 2 | 3 | `[0, 0, 0, 0, 0]` | 4, 3 |
| do 4 | none | `[0, 0, 0, 0, 0]` | 3 |
| do 3 | none | `[0, 0, 0, 0, 0]` | empty |

Order: `[0, 1, 2, 4, 3]`.

## The code

```python
def task_order(count, rules):
    unlocks = [[] for _ in range(count)]
    blockers = [0] * count
    for before, after in rules:
        unlocks[before].append(after)
        blockers[after] += 1
    ready = deque(task for task in range(count) if blockers[task] == 0)
    order = []
    while ready:
        task = ready.popleft()
        order.append(task)
        for later in unlocks[task]:
            blockers[later] -= 1
            if blockers[later] == 0:
                ready.append(later)
    return order if len(order) == count else []
```

## Detecting contradictions for free

Suppose the rules say A before B, and B before A. Neither ever reaches zero blockers, so neither enters the queue. The queue runs dry with tasks left over. That is the last line: **if fewer than `count` tasks were done, there is a cycle.**

## Why it is correct

**The order respects the rules.** A task joins the queue only when all its prerequisites are done, and so already in `order`.

**If we get stuck, no valid order exists.** Suppose tasks remain and each has an unfinished prerequisite. Start at any one and step to an unfinished prerequisite of it, then to one of *its* unfinished prerequisites, and so on. There are finitely many tasks, so you must eventually meet one twice. That loop is a cycle, and no order can satisfy a cycle.

## Cost

With `V` tasks and `E` rules, each task is handled once and each rule crossed off once.

| | Time | Extra memory |
|---|---|---|
| Brute force | O(V! · (V + E)) | O(V) |
| Kahn's algorithm | O(V + E) | O(V + E) |

The benchmark is a chain in reverse order, the last permutation tried:

| n | brute force | pattern |
|---:|---:|---:|
| 8 | 19.39 ms | 0.01 ms |
| 10 | 1.86 s | 0.02 ms |
| 100,000 | not run | 26.24 ms |

## Traps

1. **Direction of the rules.** Some problems write "to do `a`, first do `b`" as `(a, b)`, the opposite of ours. Draw one arrow from the example before coding.
2. **Forgetting tasks with no rules.** They must appear in the answer. Looping over `range(count)`, not over the rules, handles this.
3. **`[[]] * count`.** This creates one list repeated `count` times, so changing one changes all. Write `[[] for _ in range(count)]`.
4. **Forgetting the cycle check.** Returning a partial order looks plausible and is wrong.

## How to recognise it

*Prerequisites*, *dependencies*, *build order*, *must come before*, *can all courses be finished*. In graph terms: find an order for a directed graph, or prove that it has a cycle. You use this every day. Package managers and spreadsheets both do it.

## Say it in the interview

> "This is a dependency graph. I count the unfinished prerequisites of each task and put those with zero in a queue. Finishing a task reduces the count of whatever depends on it. If I can't finish them all, there's a cycle. It's linear in tasks plus rules."

## Drills

Run `pytest --mine chapters/10_topological_sort`.

**Drill A, `smallest_order(count, rules)`:** among all valid orders, return the lexicographically smallest one: the smallest possible first task, then the smallest possible second, and so on.

<details><summary>Hint</summary>

At each step several tasks may be ready. Which one do you want, and which structure hands it to you? See [chapter 07](../07_heap).
</details>

<details><summary>Solution</summary>

Replace the queue with a min-heap. The time becomes O(V log V + E).

```python
def smallest_order(count, rules):
    unlocks = [[] for _ in range(count)]
    blockers = [0] * count
    for before, after in rules:
        unlocks[before].append(after)
        blockers[after] += 1
    ready = [task for task in range(count) if blockers[task] == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        task = heapq.heappop(ready)
        order.append(task)
        for later in unlocks[task]:
            blockers[later] -= 1
            if blockers[later] == 0:
                heapq.heappush(ready, later)
    return order if len(order) == count else []
```
</details>

**Drill B, `earliest_finish(durations, rules)`:** tasks may now run in parallel, as many at once as you like. Return the earliest time everything can be done, or `-1` for a cycle.

<details><summary>Hint</summary>

A task can start when its *slowest* prerequisite has finished.
</details>

<details><summary>Solution</summary>

By the time a task leaves the queue, all its prerequisites have reported their finish times, so its own start time is final. The result is the length of the *critical path*, the chain that decides how long the project takes.

```python
def earliest_finish(durations, rules):
    count = len(durations)
    unlocks = [[] for _ in range(count)]
    blockers = [0] * count
    for before, after in rules:
        unlocks[before].append(after)
        blockers[after] += 1
    start = [0] * count
    ready = deque(task for task in range(count) if blockers[task] == 0)
    done = 0
    finish = 0
    while ready:
        task = ready.popleft()
        done += 1
        end = start[task] + durations[task]
        finish = max(finish, end)
        for later in unlocks[task]:
            start[later] = max(start[later], end)
            blockers[later] -= 1
            if blockers[later] == 0:
                ready.append(later)
    return finish if done == count else -1
```
</details>

---

[Contents](../../README.md) · Next: [11_backtracking](../11_backtracking)
