# 03 · Sliding window: reuse the previous answer

## The case

A traveller's booking history is a list of cities in order. Marketing wants to know the longest stretch of **consecutive trips with no repeated city**. Return its length.

```
["BKK", "HKT", "CNX", "HKT", "BKK"]   ->   3
```

There are two such stretches: `BKK HKT CNX` and `CNX HKT BKK`.

## Start with the obvious solution

Test every stretch.

```python
def brute_force(cities):
    best = 0
    for start in range(len(cities)):
        for end in range(start, len(cities)):
            window = cities[start:end + 1]
            if len(set(window)) == len(window):
                best = max(best, len(window))
    return best
```

There are O(n²) stretches, and checking each one costs up to O(n), so this is O(n³).

## The insight

Two observations remove almost all of that work.

1. **A repeat never goes away by growing.** If a stretch contains two `HKT`s, every longer stretch around it does too. So once a window breaks, extending it to the right is pointless. The left edge must move.
2. **The left edge never needs to go back.** If no valid window ending at trip 7 can start before trip 3, then none ending at trip 8 can either, because it would contain the same repeat.

So both edges only move forward. We slide one window across the list and repair it when it breaks.

To repair it in one step, remember where each city was last seen. If the new city is already inside the window, jump the left edge to just past that earlier visit.

## Watch it run

| right | city | what happens | window | best |
|---|---|---|---|---|
| 0 | BKK | new city | `BKK` | 1 |
| 1 | HKT | new city | `BKK HKT` | 2 |
| 2 | CNX | new city | `BKK HKT CNX` | 3 |
| 3 | HKT | seen at 1, so left becomes 2 | `CNX HKT` | 3 |
| 4 | BKK | seen at 0, so left becomes 2 | `CNX HKT BKK` | 3 |

## The code

```python
def longest_distinct_run(cities):
    last_seen = {}
    left = 0
    best = 0
    for right, city in enumerate(cities):
        if city in last_seen:
            left = max(left, last_seen[city] + 1)
        last_seen[city] = right
        best = max(best, right - left + 1)
    return best
```

The line worth understanding completely is this one:

```python
left = max(left, last_seen[city] + 1)
```

`last_seen` also remembers cities from *before* the current window. Take `a b b a`. At the second `b`, `left` jumps to 2. At the final `a`, `last_seen["a"]` is 0, so without `max` the left edge would move *back* to 1 and the window would contain `b b a`. The answer would come out as 3 instead of 2. This is the most common bug in this pattern, and the tests include it.

## Why it is correct

Invariant: *after processing position `right`, `left` is the smallest start for which `left..right` has no repeats.*

The new window can only be broken by the new city. If its last visit is inside the window, any valid window must start after that visit, and starting right after it is enough. If the last visit is outside, nothing broke. Either way `left` is the smallest valid start, so `right - left + 1` is the longest valid stretch ending here. Every stretch ends somewhere, so the maximum over all `right` is the answer.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n³) | O(n) |
| Sliding window | O(n) | O(distinct cities) |

| n | brute force | pattern |
|---:|---:|---:|
| 100 | 2.58 ms | 0.01 ms |
| 400 | 114.24 ms | 0.04 ms |
| 100,000 | not run | 10.00 ms |

From 100 to 400 trips, 4 times the data made the brute force about 44 times slower. Pure O(n³) predicts 64. Building small sets has fixed overheads, so small inputs sit below the prediction.

## The two templates

Most window questions are one of these.

**Fixed size.** The window always has `k` items. Add the one entering, subtract the one leaving.

**Variable size.** Grow on the right every step, shrink on the left while a condition holds:

```python
left = 0
for right, item in enumerate(items):
    add(item)
    while window_must_shrink():
        remove(items[left])
        left += 1
    record_answer()
```

It looks like O(n²) because of the nested `while`. It is not: `left` only increases and can pass each item once, so all the `while` steps *across the whole run* add up to at most `n`. This is called an amortised argument, and interviewers like to ask for it.

## Traps

1. **Moving `left` backwards.** Covered above. Use `max`.
2. **Length off by one.** Both edges are included, so it is `right - left + 1`.
3. **Negative numbers.** "Shortest run with sum at least T" by sliding window needs non-negative values. With negatives, growing the window can lower the sum and the logic collapses. Use [prefix sums](../04_prefix_sums).
4. **Subarray or subsequence?** A window is contiguous. If the question allows gaps, this is the wrong tool.

## How to recognise it

*Longest*, *shortest* or *best* + *contiguous* / *consecutive* / *substring* / *subarray*. Then check that breaking the rule is permanent as the window grows. If it is, slide.

## Say it in the interview

> "Once a window has a repeat, growing it can't help, so I only move the left edge forward. I store the last position of each city. When a city repeats inside the window, I jump left past its previous position. Both edges only move right, so it's linear."

## Drills

Run `pytest --mine chapters/03_sliding_window`.

**Drill A, `best_k_days(revenue, k)`:** the highest total over exactly `k` consecutive days, or `None` if there are fewer than `k` days. Revenue can be negative.

<details><summary>Hint</summary>

Two neighbouring windows share `k - 1` days. What changes between them?
</details>

<details><summary>Solution</summary>

Starting `best` from the first real window, not from `0`, is what makes all-negative input work.

```python
def best_k_days(revenue, k):
    if k <= 0 or k > len(revenue):
        return None
    window = sum(revenue[:k])
    best = window
    for right in range(k, len(revenue)):
        window += revenue[right] - revenue[right - k]
        best = max(best, window)
    return best
```
</details>

**Drill B, `shortest_run_reaching(bookings, target)`:** all counts and the target are positive. Return the length of the shortest run of days whose total is at least the target, or `None`.

<details><summary>Hint</summary>

This is the variable template, with the answer recorded *inside* the shrinking loop. Why inside?
</details>

<details><summary>Solution</summary>

We want the shortest window, so every time the window is good enough we record it and then try to make it smaller.

```python
def shortest_run_reaching(bookings, target):
    left = 0
    window = 0
    best = None
    for right, count in enumerate(bookings):
        window += count
        while window >= target and left <= right:
            length = right - left + 1
            best = length if best is None else min(best, length)
            window -= bookings[left]
            left += 1
    return best
```
</details>

---

[Contents](../../README.md) · Next: [04_prefix_sums](../04_prefix_sums)
