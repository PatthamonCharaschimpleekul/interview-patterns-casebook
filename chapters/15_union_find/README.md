# 15 · Union-find: who belongs together?

## The case

A new airline opens its routes one at a time. Flights go both ways. After how many routes can passengers travel between **every** pair of cities, with as many connections as needed? Return `-1` if that never happens.

```
5 cities, routes = [(0,1), (2,3), (1,0), (3,4), (1,2), (0,4)]   ->   5
```

The fifth route, `(1, 2)`, joins the groups `{0, 1}` and `{2, 3, 4}`.

## Start with the obvious solution

After each new route, start in city 0 and see how far you get.

```python
def brute_force(count, routes):
    if count <= 1:
        return 0
    neighbours = [[] for _ in range(count)]
    for used, (a, b) in enumerate(routes, start=1):
        neighbours[a].append(b)
        neighbours[b].append(a)
        reached = {0}
        stack = [0]
        while stack:
            for city in neighbours[stack.pop()]:
                if city not in reached:
                    reached.add(city)
                    stack.append(city)
        if len(reached) == count:
            return used
    return -1
```

Each search is O(V + E), and there are `E` of them. Almost everything in one search is identical to the search before.

## The insight

We do not care *how* cities are connected, only **which group** each is in. Adding a route does one of two things:

- The cities are in the same group: nothing changes.
- They are in different groups: the groups merge.

There is no need to look at the rest of the network. We need a structure with two fast operations: *which group is this in?* (`find`) and *merge these two* (`union`).

**Give each group a leader.** Every city points to a parent, and following the parents leads to the leader, who points to itself. Two cities are in the same group exactly when they have the same leader. To merge two groups, let one leader point to the other.

Two small improvements keep these chains short:

```python
def find(parent, item):
    while parent[item] != item:
        parent[item] = parent[parent[item]]
        item = parent[item]
    return item
```

`parent[item] = parent[parent[item]]` makes each visited city skip one level, so every search shortens the path for later ones. This is **path compression** (this version is called path halving).

```python
def union(parent, size, a, b):
    a, b = find(parent, a), find(parent, b)
    if a == b:
        return False
    if size[a] < size[b]:
        a, b = b, a
    parent[b] = a
    size[a] += size[b]
    return True
```

The smaller group joins the larger one: **union by size**. A city's distance to its leader grows only when its group at least doubles, so it never exceeds log₂ n.

Together they make each operation *almost* constant on average. The exact bound grows so slowly that it stays below 5 for any input that fits in a computer.

## Watch it run

| # | route | leaders | groups | number of groups |
|---|---|---|---|---|
| 1 | (0, 1) | leaders 0 and 1, merge | {0, 1} {2} {3} {4} | 4 |
| 2 | (2, 3) | leaders 2 and 3, merge | {0, 1} {2, 3} {4} | 3 |
| 3 | (1, 0) | both led by 0, nothing to do | {0, 1} {2, 3} {4} | 3 |
| 4 | (3, 4) | leaders 2 and 4, merge | {0, 1} {2, 3, 4} | 2 |
| 5 | (1, 2) | leaders 0 and 2, merge | {0, 1, 2, 3, 4} | 1 |

Route 3 changes nothing: both cities already have the same leader.

## The code

```python
def routes_until_connected(count, routes):
    if count <= 1:
        return 0
    parent = list(range(count))
    size = [1] * count
    groups = count
    for used, (a, b) in enumerate(routes, start=1):
        if union(parent, size, a, b):
            groups -= 1
            if groups == 1:
                return used
    return -1
```

We never look for "is everything connected?" We start with `count` groups and subtract one for every real merge. One group left means everyone is connected.

## Why it is correct

Invariant: *two cities have the same leader exactly when the routes so far connect them.* At the start every city is alone. A route between two groups makes everyone in one reachable from everyone in the other, and the merge gives them all the same leader. A route inside a group connects nothing new, and we change nothing.

`groups` counts the leaders, so it is 1 exactly when all cities are connected.

## Union-find or BFS?

| Situation | Better |
|---|---|
| Connections **arrive over time**, questions in between | Union-find |
| One fixed graph, one question | [BFS](../09_bfs) or DFS |
| Shortest path wanted | BFS. Union-find knows *whether*, not *how* |
| Connections get **removed** | Neither directly. If all removals are known in advance, process them backwards as additions |

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | O(E · (V + E)) | O(V + E) |
| Union-find | almost O(V + E) | O(V) |

| n | brute force | pattern |
|---:|---:|---:|
| 500 | 10.17 ms | 0.11 ms |
| 2,000 | 166.61 ms | 0.44 ms |
| 100,000 | not run | 23.80 ms |

## Traps

1. **Comparing `parent[a] == parent[b]`.** Parents are not leaders. Always compare `find(a)` with `find(b)`.
2. **Linking the items instead of their leaders.** `parent[a] = b` tears `a` away from its own group.
3. **Reducing `groups` on every route.** Only a real merge counts, which is why `union` returns `True` or `False`.
4. **Leaving out both improvements.** Then chains can grow to length `n`, and you are back to O(n) per operation.

## How to recognise it

*Connected*, *same group*, *merge accounts*, *redundant connection*, *number of components while edges are added*. It is also the engine of Kruskal's algorithm for the cheapest network that connects everything.

## Say it in the interview

> "Routes arrive over time and I only need to know which cities are in the same group, so I'll use union-find with path compression and union by size. I start with n groups and subtract one per real merge. When one group is left, everything is connected. It's practically linear."

## Drills

Run `pytest --mine chapters/15_union_find`.

**Drill A, `first_redundant(count, routes)`:** return the first route that joins two cities that were already connected, or `None`.

<details><summary>Hint</summary>

What does `union` return for such a route?
</details>

<details><summary>Solution</summary>

A route inside one group closes a loop. That makes this a cycle detector for undirected graphs.

```python
def first_redundant(count, routes):
    parent = list(range(count))
    size = [1] * count
    for a, b in routes:
        if not union(parent, size, a, b):
            return a, b
    return None
```
</details>

**Drill B, `merge_accounts(accounts)`:** each account is a list of email addresses. Accounts that share an address belong to the same person, and so do chains of such accounts. Return each person's addresses, sorted, and the list of people sorted too.

<details><summary>Hint</summary>

What are the items being grouped, the accounts or the addresses? How do you notice that two accounts share an address?
</details>

<details><summary>Solution</summary>

Group the *accounts*. A dictionary remembers the first account that used each address, and any later account with the same address is merged with it. At the end, collect the addresses by leader.

```python
def merge_accounts(accounts):
    parent = list(range(len(accounts)))
    size = [1] * len(accounts)
    owner = {}
    for i, emails in enumerate(accounts):
        for email in emails:
            if email in owner:
                union(parent, size, i, owner[email])
            else:
                owner[email] = i
    people = {}
    for email, i in owner.items():
        people.setdefault(find(parent, i), []).append(email)
    return sorted(sorted(emails) for emails in people.values())
```
</details>

---

[Contents](../../README.md) · Next: [16_dijkstra](../16_dijkstra)
