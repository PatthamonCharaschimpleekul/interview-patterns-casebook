# 04 · Prefix sums: turn ranges into subtractions

## The case

A hotel logs its **net bookings** per day: new bookings minus cancellations, so a day can be negative. An analyst asks how many runs of consecutive days had a net change of exactly `target`.

```
changes = [3, -1, 2, -2, 4], target = 2   ->   4
```

The four runs are `[3, -1]`, `[2]`, `[3, -1, 2, -2]` and `[-2, 4]`.

A [sliding window](../03_sliding_window) looks tempting and fails. With negative days, a total that is too big might come back down later, so there is no safe moment to shrink.

## Start with the obvious solution

```python
def brute_force(changes, target):
    count = 0
    for start in range(len(changes)):
        running = 0
        for end in range(start, len(changes)):
            running += changes[end]
            if running == target:
                count += 1
    return count
```

This already avoids re-adding each run from scratch by carrying `running` along. It is still O(n²), because there are that many runs.

## The insight

Think of a car's odometer. To know how far you drove between two towns, you do not add up every street. You subtract two readings.

Let `prefix` be the total of all days so far. Then:

```
sum of days i..j  =  prefix after day j  -  prefix before day i
```

We want that difference to equal `target`. Rearranged:

```
prefix before day i  =  prefix after day j  -  target
```

Standing at day `j`, the right-hand side is a known number. So the question becomes "how many times have I seen exactly this reading before?", and that is the hash map question from [chapter 01](../01_hash_map). Two simple ideas combine into one that solves a hard-looking problem.

## Watch it run

Target is 2. The reading 0 has been seen once before we start.

| change | prefix | looking for (prefix - 2) | hits | count |
|---|---|---|---|---|
| 3 | 3 | 1 | 0 | 0 |
| -1 | 2 | 0 | 1 | 1 |
| 2 | 4 | 2 | 1 | 2 |
| -2 | 2 | 0 | 1 | 3 |
| 4 | 6 | 4 | 1 | 4 |

Each hit is one run that **ends today**. On the third day there is one hit, for the run `[2]`: the total before that day was 2, and it is 4 now.

## The code

```python
def count_periods(changes, target):
    seen = Counter({0: 1})
    prefix = 0
    count = 0
    for change in changes:
        prefix += change
        count += seen[prefix - target]
        seen[prefix] += 1
    return count
```

**Why `Counter({0: 1})`?** Before the first day the odometer reads 0, and that reading counts. It represents runs that start on day one. Without it, `[2]` with target `2` would return 0, because `prefix - target = 0` would never have been "seen".

**Why count first, then record?** If we recorded today's reading first, then with `target = 0` it would match itself, counting an empty run.

## Why it is correct

Invariant: *before processing day `j`, `seen[x]` is the number of starting points `i ≤ j` whose reading before day `i` was `x`.* Each run ending at `j` corresponds to exactly one starting point, and it has the right total exactly when its reading equals `prefix - target`. So `seen[prefix - target]` counts the runs ending at `j`: all of them, and none twice. Summing over `j` covers every run once.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Prefix sums + hash map | O(n) on average | O(n) |

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 14.27 ms | 0.14 ms |
| 4,000 | 226.70 ms | 0.39 ms |
| 100,000 | not run | 9.79 ms |

## Traps

1. **Forgetting the initial zero.** Symptom: every run that starts at the beginning is missed.
2. **A set instead of a counter.** Readings can repeat, and each repeat is a different run.
3. **Off by one in the range formula.** With `prefix[0] = 0` and `prefix[k]` = total of the first `k` items, the sum of `start..end` inclusive is `prefix[end + 1] - prefix[start]`. Write this down before coding.
4. **Data that changes.** Prefix sums assume a fixed array. If values are updated between queries, you need a Fenwick tree or a segment tree.

## How to recognise it

*Sum of a subarray*, *many range queries*, *exactly k*, *equal numbers of X and Y*, *divisible by k*, especially when **values may be negative**. The general principle: if a range property can be written as (state at end) minus (state at start), store the states.

## Say it in the interview

> "Values can be negative, so a sliding window isn't safe. I'll keep a running total. A run ending here sums to target exactly when an earlier running total equals current minus target. I count earlier totals in a dictionary, starting with zero seen once. Linear time and space."

## Drills

Run `pytest --mine chapters/04_prefix_sums`.

**Drill A, `range_totals(values, queries)`:** answer many `(start, end)` queries, both ends inclusive.

<details><summary>Hint</summary>

Build the readings once. The extra leading zero saves you from a special case at `start = 0`.
</details>

<details><summary>Solution</summary>

O(n) to prepare, then O(1) per query.

```python
def range_totals(values, queries):
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    return [prefix[end + 1] - prefix[start] for start, end in queries]
```
</details>

**Drill B, `longest_balanced(days)`:** each day is `1` (sunny) or `0` (rainy). Return the length of the longest run with equally many of each.

<details><summary>Hint</summary>

Count a rainy day as `-1`. What does "balanced" mean for the sum? And since you want the *longest* run, which occurrence of a reading should you remember?
</details>

<details><summary>Solution</summary>

Balanced means the sum is zero, so two readings are equal. For the longest run we keep only the **first** time each reading appears. The start reading `0` sits at position `-1`, just before the first day.

```python
def longest_balanced(days):
    first_seen = {0: -1}
    balance = 0
    best = 0
    for i, day in enumerate(days):
        balance += 1 if day == 1 else -1
        if balance in first_seen:
            best = max(best, i - first_seen[balance])
        else:
            first_seen[balance] = i
    return best
```
</details>

---

[Contents](../../README.md) · Next: [05_binary_search_on_answer](../05_binary_search_on_answer)
