# 02 · Two pointers: let sorted order eliminate work

## The case

The gift card from [chapter 01](../01_hash_map) is back, but the customer is more flexible: buy two different activities and spend **as much as possible without going over**. The prices arrive **sorted from cheapest to most expensive**. Return the best total, or `None` if no pair fits.

```
prices = [10, 25, 40, 55, 80], budget = 70   ->   65   (10 + 55, or 25 + 40)
```

A hash map no longer works. It answers "is there exactly a 45?", and we now need "what is the largest price that is at most 45?"

## Start with the obvious solution

```python
def brute_force(prices, budget):
    best = None
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            total = prices[i] + prices[j]
            if total <= budget and (best is None or total > best):
                best = total
    return best
```

All pairs again, O(n²). The input being sorted has not been used at all, and unused information in the problem statement is the strongest hint you will get.

## The insight

Put one finger on the cheapest item and one on the most expensive. Their total tells you something about many pairs at once.

**Total is over budget.** The right item is too expensive even with the *cheapest* partner still available. Every other partner costs at least as much, so every pair using the right item fails. Discard it.

**Total is within budget.** This is the best the left item can do, because its partner is already the most expensive one still available. Record the total, then discard the left item.

Every comparison eliminates one item for good, along with all of its remaining pairs. There are `n` items, so there are at most `n - 1` comparisons.

## Watch it run

Budget is 70.

| left | right | total | decision | best |
|---|---|---|---|---|
| 10 | 80 | 90 | over: discard 80 | None |
| 10 | 55 | 65 | fits: record, discard 10 | 65 |
| 25 | 55 | 80 | over: discard 55 | 65 |
| 25 | 40 | 65 | fits: record, discard 25 | 65 |

Four comparisons instead of ten. Notice that the best total was found in the middle of the run, which is why we record as we go.

## The code

```python
def best_pair_total(prices, budget):
    left, right = 0, len(prices) - 1
    best = None
    while left < right:
        total = prices[left] + prices[right]
        if total > budget:
            right -= 1
        else:
            if best is None or total > best:
                best = total
            left += 1
    return best
```

## Why it is correct

The danger in any elimination method is throwing away the answer. The invariant: *the best pair is either already recorded in `best` or lies entirely within `left..right`.*

- At the start the range is everything, so it holds.
- When we discard the right item, all of its pairs in the range are over budget. None of them can be the answer.
- When we discard the left item, we have just recorded its best affordable pair. Nothing better is lost.

When the pointers meet, no pairs remain in the range, so the best must be in `best`.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Two pointers | O(n) if sorted, O(n log n) if you must sort | O(1) |

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 18.73 ms | 0.06 ms |
| 4,000 | 293.12 ms | 0.21 ms |
| 100,000 | not run | 5.38 ms |

## Traps

1. **`while left <= right`.** This allows both fingers on the same item. A pair needs two items, so use `<`.
2. **Unsorted input.** The elimination argument depends on order. Without it, the code returns wrong answers silently.
3. **Moving both pointers in one step.** Each comparison justifies discarding *one* item. Moving both skips pairs you never ruled out.
4. **`best = 0` as the starting value.** Then "no pair fits" looks the same as "the best total is 0". `None` keeps the two apart.

## How to recognise it

Signals: *sorted array*, *pair or triple with a sum condition*, *palindrome*, *in place*, *O(1) extra space*. The test to apply: can one comparison of the two ends rule out an end completely? If yes, two pointers work.

There is a second flavour, where both pointers move left to right at different speeds: a **reader** looks at everything and a **writer** marks where the next kept item goes. Drill B uses it.

## Say it in the interview

> "The list is sorted, so I'll start with the cheapest and the most expensive. If they're over budget, the expensive one can't work with anyone, so I drop it. If they fit, that's the best the cheap one can do, so I record it and move on. Each step removes one item, so it's linear with constant space."

## Drills

Run `pytest --mine chapters/02_two_pointers`.

**Drill A, `count_affordable_pairs(prices, budget)`:** the list is sorted. Count the pairs whose total is at most the budget.

<details><summary>Hint</summary>

If `prices[left] + prices[right]` fits, what do you know about `left` paired with everything between them?
</details>

<details><summary>Solution</summary>

All partners from `left + 1` to `right` are no more expensive than `prices[right]`, so all of them fit. That is `right - left` pairs counted in one step.

```python
def count_affordable_pairs(prices, budget):
    left, right = 0, len(prices) - 1
    count = 0
    while left < right:
        if prices[left] + prices[right] > budget:
            right -= 1
        else:
            count += right - left
            left += 1
    return count
```
</details>

**Drill B, `dedupe_sorted(values)`:** remove duplicates from a sorted list *in place* and return the new length `k`. The first `k` slots must hold the distinct values.

<details><summary>Hint</summary>

Use a reader and a writer. When does the writer advance?
</details>

<details><summary>Solution</summary>

`write` never overtakes the reader, so we never overwrite something we have not read yet.

```python
def dedupe_sorted(values):
    write = 0
    for value in values:
        if write == 0 or value != values[write - 1]:
            values[write] = value
            write += 1
    return write
```
</details>

---

[Contents](../../README.md) · Next: [03_sliding_window](../03_sliding_window)
