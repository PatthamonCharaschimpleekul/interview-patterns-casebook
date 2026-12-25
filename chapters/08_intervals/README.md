# 08 · Intervals: sort first, then sweep

## The case

An airport publishes runway closures as `(start, end)` hours. The list is messy, with overlaps and no order. Produce the clean version, where closures that overlap **or touch** are merged.

```
[(8, 10), (1, 3), (2, 6), (6, 7)]   ->   [(1, 7), (8, 10)]
```

`(2, 6)` and `(6, 7)` touch at 6, so the runway never opens between them.

## Start with the obvious solution

Find any two that overlap, merge them, and repeat until nothing changes.

```python
def brute_force(closures):
    merged = [list(c) for c in closures]
    changed = True
    while changed:
        changed = False
        for i in range(len(merged)):
            for j in range(i + 1, len(merged)):
                a, b = merged[i], merged[j]
                if a[0] <= b[1] and b[0] <= a[1]:
                    merged[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    del merged[j]
                    changed = True
                    break
            if changed:
                break
    return sorted(tuple(c) for c in merged)
```

This works. But finding that nothing overlaps already takes O(n²) comparisons, and every merge restarts the search, so the worst case is O(n³).

The useful part is the overlap test: `a` and `b` overlap or touch exactly when `a.start <= b.end and b.start <= a.end`. It is easiest to derive from the opposite. They are *apart* when one starts after the other ends.

## The insight

The trouble is that a closure may overlap one anywhere in the list. **Sort by start time** and that problem disappears.

After sorting, walk through and keep the block you are currently building. The next closure starts at or after everything already seen. So there are two cases:

- It starts at or before the block's end: extend the block.
- It starts after the block's end: there is a gap. Nothing later can fill that gap, because everything later starts even later. The block is finished.

One comparison per closure, always against the latest block.

## Watch it run

| closure | decision | merged |
|---|---|---|
| (1, 3) | first block | `[(1, 3)]` |
| (2, 6) | 2 <= 3: extend | `[(1, 6)]` |
| (6, 7) | 6 <= 6: extend | `[(1, 7)]` |
| (8, 10) | 8 > 7: new block | `[(1, 7), (8, 10)]` |

## The code

```python
def merge_closures(closures):
    merged = []
    for start, end in sorted(closures):
        if merged and start <= merged[-1][1]:
            last_start, last_end = merged[-1]
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged
```

**Why `max(last_end, end)`?** Sorting by start says nothing about ends. In `[(1, 10), (2, 3)]`, the second closure lies inside the first. Taking `end` directly would shrink the block to `(1, 3)`. This is the classic bug here.

## Why it is correct

Invariant: *`merged` is the correct answer for the closures processed so far, and its last block has the latest end of all blocks.*

A new closure cannot touch an earlier block unless it also touches the last one. It starts no earlier than the last block's start, and that start is already past the end of every earlier block. So comparing with the last block is enough, and both cases keep the invariant.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force, nothing overlaps | O(n²) | O(n) |
| Sort and sweep | O(n log n) | O(n) |

The sweep itself is O(n). Sorting dominates.

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 26.64 ms | 0.06 ms |
| 4,000 | 427.14 ms | 0.34 ms |
| 100,000 | not run | 15.61 ms |

## Which end do I sort by?

This choice decides most interval questions:

| Goal | Sort by | Why |
|---|---|---|
| Merge, find gaps | start | The next one can only touch the current block |
| Fit in the most non-overlapping ones | **end** | Finishing early leaves the most room |
| Count how many overlap at once | start, plus a [heap](../07_heap) of ends | You need the earliest departure |

## Traps

1. **Forgetting `max`.** See above.
2. **Do touching intervals merge?** `<=` merges them and `<` keeps them apart. Ask. For hotel nights, `(1, 3)` and `(3, 5)` do not conflict. For closures, they join.
3. **`closures.sort()` changes the caller's list.** `sorted(closures)` does not.
4. **Sorting by start to choose the most bookings.** One long early booking can block many short ones. Drill A shows it.

## How to recognise it

*Meetings*, *bookings*, *time ranges*, *overlap*, *free slots*, *coverage*. Almost every interval question begins with a sort. The thinking goes into choosing the key.

## Say it in the interview

> "I'll sort by start. Then each interval either overlaps the last merged block, and I extend its end with max, or it starts after it, and I open a new block. Can I assume touching intervals should merge? Sorting dominates, n log n."

## Drills

Run `pytest --mine chapters/08_intervals`.

**Drill A, `most_bookings(requests)`:** one meeting room, many requests. What is the largest number you can accept without overlap? Back-to-back bookings are fine.

<details><summary>Hint</summary>

Test your sorting rule on `[(1, 10), (2, 3), (4, 5)]`. Which rule picks two?
</details>

<details><summary>Solution</summary>

Always take the request that **ends earliest**. The proof is an *exchange argument*: take any best plan and swap its first booking for the one that ends earliest. That one ends no later, so everything after it still fits, and the plan is just as large. Repeat for the rest. So some best plan is exactly the greedy one.

```python
def most_bookings(requests):
    accepted = 0
    free_from = float("-inf")
    for start, end in sorted(requests, key=lambda r: r[1]):
        if start >= free_from:
            accepted += 1
            free_from = end
    return accepted
```
</details>

**Drill B, `open_gaps(closures, season_start, season_end)`:** return the periods in the season when the runway is open.

<details><summary>Hint</summary>

Merge first. Then move a cursor through the season. Remember that closures may stick out on either side of it.
</details>

<details><summary>Solution</summary>

The cursor marks the first moment not yet explained. A closure starting after the cursor reveals a gap.

```python
def open_gaps(closures, season_start, season_end):
    gaps = []
    cursor = season_start
    for start, end in merge_closures(closures):
        if start > cursor:
            gaps.append((cursor, min(start, season_end)))
        cursor = max(cursor, end)
        if cursor >= season_end:
            break
    if cursor < season_end:
        gaps.append((cursor, season_end))
    return gaps
```
</details>

---

[Contents](../../README.md) · Next: [09_bfs](../09_bfs)
