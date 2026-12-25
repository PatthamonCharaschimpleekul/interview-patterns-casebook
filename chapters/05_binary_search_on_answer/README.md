# 05 · Binary search on the answer

## The case

A shuttle must move tour groups to the airport. Groups leave **in the given order**, a group **cannot be split**, and the shuttle runs once per day. All groups must be moved within `days` days. What is the smallest shuttle capacity that works?

```
groups = [4, 2, 6, 3, 5], days = 3   ->   8
```

With 8 seats: `4+2`, then `6`, then `3+5`. With 7 seats, the last two groups no longer fit together and a fourth day is needed.

## Start with the obvious solution

First solve an easier question: *if I tell you the capacity, how many days do you need?* Fill each day until the next group does not fit.

```python
def days_needed(groups, capacity):
    days = 1
    load = 0
    for size in groups:
        if load + size > capacity:
            days += 1
            load = 0
        load += size
    return days
```

Then try capacities one at a time.

```python
def brute_force(groups, days):
    capacity = max(groups)
    while days_needed(groups, capacity) > days:
        capacity += 1
    return capacity
```

We start from `max(groups)`, because the largest group must fit in one trip.

If there are `n` groups and the total is `S`, this tries up to `S` capacities at O(n) each. When `S` is a billion, it never finishes.

## The insight

Line up all the capacities and mark whether each one works:

```
capacity   6    7    8    9    10   11  ...  20
works?     no   no   YES  YES  YES  YES ...  YES
```

It switches from *no* to *yes* once and never switches back, because a bigger shuttle can always run the smaller shuttle's schedule. This is called **monotonicity**, and it is the only thing binary search needs. The array does not have to exist. Being able to *test* a candidate is enough.

So we are not searching the data. We are searching the range of possible answers for the first *yes*.

## Watch it run

| range | test capacity | days needed | within 3 days? | new range |
|---|---|---|---|---|
| 6..20 | 13 | 2 | yes, keep it as a candidate | 6..13 |
| 6..13 | 9 | 3 | yes, keep it as a candidate | 6..9 |
| 6..9 | 7 | 4 | no, go higher | 8..9 |
| 8..9 | 8 | 3 | yes, keep it as a candidate | **8** |

Four tests instead of a scan. For a range of a billion, about 30 tests are enough, since 2³⁰ is just over a billion.

## The code

```python
def min_capacity(groups, days):
    low, high = max(groups), sum(groups)
    while low < high:
        mid = (low + high) // 2
        if days_needed(groups, mid) <= days:
            high = mid
        else:
            low = mid + 1
    return low
```

This is the "find the first yes" template. Learn this one version and use it everywhere:

- `high = mid` when the test passes, because `mid` might be the answer and must stay in the range.
- `low = mid + 1` when it fails, because `mid` is ruled out.
- `while low < high`, ending when one candidate is left.

## Why it is correct, and why it stops

Invariant: *the smallest working capacity is always within `low..high`.* It is true at the start: nothing below `max(groups)` works, and `sum(groups)` moves everyone in one day. Each branch removes only candidates that cannot be the first *yes*.

It stops because the range shrinks every time. `mid` rounds down, so `mid < high` whenever `low < high`. That means `high = mid` strictly shrinks the range, and `low = mid + 1` always does.

One more piece deserves a proof: that filling each day greedily gives the fewest days. Loading as much as possible today never leaves tomorrow with more groups than any other plan would, so no plan gets ahead of the greedy one.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n · S) | O(1) |
| Binary search | O(n · log S) | O(1) |

| n | brute force | pattern |
|---:|---:|---:|
| 100 | 14.00 ms | 0.05 ms |
| 400 | 214.37 ms | 0.19 ms |
| 100,000 | not run | 67.74 ms |

## Traps

1. **Infinite loop.** `low = mid` combined with a `mid` that rounds down gets stuck when `high = low + 1`. The template above avoids this.
2. **Bad bounds.** Starting at `low = 1` breaks `days_needed`: a group larger than the capacity would be loaded anyway. Ask what the smallest and largest sensible answers are.
3. **Searching something not monotone.** Before coding, say the sentence "if X works, then X + 1 works". If you cannot defend it, stop.
4. **Rounding up with floats.** `math.ceil(a / b)` loses precision for huge integers. Use `(a + b - 1) // b`.

## How to recognise it

*Minimise the maximum*, *maximise the minimum*, *smallest capacity / speed / time such that...*, or a huge numeric range (10⁹) with a small `n`. Ask yourself: is it easier to *check* an answer than to *find* one?

## Say it in the interview

> "If a capacity works, any larger one works, so feasibility is monotone. I can check one capacity in linear time with a greedy pass. So I'll binary search between the largest group and the total for the first capacity that works. That's n log of the sum."

## Drills

Run `pytest --mine chapters/05_binary_search_on_answer`.

**Drill A, `first_at_least(values, target)`:** the first index in a sorted list whose value is at least `target`, or `len(values)` if there is none.

<details><summary>Hint</summary>

It is the same template. Which value of `high` lets you return `len(values)`?
</details>

<details><summary>Solution</summary>

`high` starts at `len(values)`, one past the end, because that is a possible answer. Python ships this as `bisect.bisect_left`. Use the library in real work and know how to write it by hand.

```python
def first_at_least(values, target):
    low, high = 0, len(values)
    while low < high:
        mid = (low + high) // 2
        if values[mid] >= target:
            high = mid
        else:
            low = mid + 1
    return low
```
</details>

**Drill B, `min_review_speed(piles, hours)`:** a moderator reads one pile of reviews at a time. In any hour they read up to `speed` reviews from a single pile, and they do not start another pile in the same hour. Return the slowest speed that finishes within `hours` (at least one hour per pile is guaranteed).

<details><summary>Hint</summary>

How many hours does one pile take at a given speed? Is "finishes in time" monotone in speed?
</details>

<details><summary>Solution</summary>

A pile takes `pile / speed` hours, rounded up. Reading faster never takes longer, so the test is monotone.

```python
def min_review_speed(piles, hours):
    low, high = 1, max(piles)
    while low < high:
        speed = (low + high) // 2
        needed = sum((pile + speed - 1) // speed for pile in piles)
        if needed <= hours:
            high = speed
        else:
            low = speed + 1
    return low
```
</details>

---

[Contents](../../README.md) · Next: [06_monotonic_stack](../06_monotonic_stack)
