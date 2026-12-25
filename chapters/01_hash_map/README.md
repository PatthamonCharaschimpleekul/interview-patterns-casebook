# 01 · Hash map: remember what you have seen

## The case

A travel site sells activity vouchers. A customer has a gift card with a fixed balance and wants to spend **all of it on exactly two activities**. Given the list of prices in display order, return the positions of the first pair that adds up to the balance, or `None`.

"First" needs a definition, so we pick one: the pair that completes earliest while reading left to right, and if several partners fit, the earliest partner.

```
prices = [40, 25, 60, 35, 75], budget = 100   ->   (0, 2)   because 40 + 60 = 100
```

`25 + 75` also works, but it completes at position 4, later than position 2.

## Start with the obvious solution

Try every pair.

```python
def brute_force(prices, budget):
    for j in range(len(prices)):
        for i in range(j):
            if prices[i] + prices[j] == budget:
                return i, j
    return None
```

This is correct, and in an interview you should say it out loud before anything else. It proves you understood the question and gives you something to improve.

For `n` prices there are `n(n-1)/2` pairs, so the time is O(n²). With 100,000 prices that is about 5 billion checks. Python does very roughly 10 to 50 million simple steps per second, so this takes minutes when the limit is usually a few seconds.

## The insight

Look at what the inner loop is really asking. When we stand at `60` with a budget of `100`, we do not need to look at every earlier price. We need the answer to one yes/no question:

> Have I already seen a 40?

The partner is not unknown. It is forced: `need = budget - price`. Whenever you find yourself scanning old data to answer "have I seen exactly this value?", a dictionary answers it in one step on average.

So we trade memory for time: store each price as we pass it, and look up instead of scanning.

## Watch it run

| j | price | need | seen so far | found? |
|---|---|---|---|---|
| 0 | 40 | 60 | empty | no, store it |
| 1 | 25 | 75 | `{40: 0}` | no, store it |
| 2 | 60 | 40 | `{40: 0, 25: 1}` | yes, return `(0, 2)` |

## The code

```python
def first_pair(prices, budget):
    first_seen = {}
    for j, price in enumerate(prices):
        need = budget - price
        if need in first_seen:
            return first_seen[need], j
        first_seen.setdefault(price, j)
    return None
```

Two lines carry all the subtlety:

- **The lookup comes before the insert.** With `prices = [50, 10]` and `budget = 100`, inserting first would let `50` find itself and report the same activity twice.
- **`setdefault`, not `first_seen[price] = j`.** `setdefault` writes only if the key is missing, so for duplicates we keep the earliest position, as the problem asks.

## Why it is correct

The loop keeps one promise, called an **invariant**: *before step `j`, `first_seen` holds every distinct price from positions `0..j-1`, each mapped to its earliest position.*

- It holds at the start, because there are no earlier positions and the dictionary is empty.
- Each step preserves it, because we add `prices[j]` only if that price is new.

Now suppose the first pair completes at `j`. Its partner lies somewhere in `0..j-1`, so the invariant says the lookup finds it and returns the earliest one. If the lookup fails at every `j`, no pair exists. Those two sentences are the whole proof.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Hash map | O(n) on average | O(n) |

Measured here with no valid pair, which is the worst case:

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 13.83 ms | 0.10 ms |
| 4,000 | 232.79 ms | 0.37 ms |
| 100,000 | not run | 10.05 ms |

Going from 1,000 to 4,000 items is 4 times the data. The brute force got about 17 times slower, close to the 4² = 16 that O(n²) predicts.

## Traps

1. **Pairing an item with itself.** Look up first, insert second.
2. **Sorting first.** Sorting destroys the original positions, which are the answer here. If the question asks only for the values, sorting plus [two pointers](../02_two_pointers) is a good alternative with O(1) extra memory.
3. **Unhashable keys.** A list cannot be a dictionary key. Convert it with `tuple(...)` or `"".join(...)`.
4. **`if first_seen.get(need):`** fails when the stored position is `0`, because `0` is falsy. Use `if need in first_seen`.

## How to recognise it

Reach for a hash map when you hear: *pair that sums to*, *seen before*, *duplicate*, *count of each*, *group by*, *first unique*. The common shape is an **exact match** against earlier data. If the match is "nearest" or "at most" instead of exact, a dictionary does not help. Think sorting, two pointers or a heap.

## Say it in the interview

> "Checking all pairs is quadratic. For each price the partner is fixed, it's budget minus price, so I only need to know if I've seen that value. I'll keep a dictionary from price to first index. One pass, linear time, linear space."

## Drills

Write these in [`starter.py`](starter.py), then run `pytest --mine chapters/01_hash_map`.

**Drill A, `count_pairs(prices, budget)`:** return how many pairs of positions add up to the budget. `[50, 50, 50]` with budget `100` gives `3`.

<details><summary>Hint</summary>

Store how many times each price has appeared, not where. When you reach a price, how many new pairs does it complete?
</details>

<details><summary>Solution</summary>

Each price completes one pair with *every* earlier copy of its partner, so add the count. A `Counter` returns `0` for missing keys, which removes the special case.

```python
def count_pairs(prices, budget):
    seen = Counter()
    total = 0
    for price in prices:
        total += seen[budget - price]
        seen[price] += 1
    return total
```
</details>

**Drill B, `group_codes(codes)`:** group codes that use the same letters, keeping the order of first appearance. `["bkk", "hkt", "kbk"]` gives `[["bkk", "kbk"], ["hkt"]]`.

<details><summary>Hint</summary>

Find a key that is identical for all members of a group and different across groups.
</details>

<details><summary>Solution</summary>

Sorting the letters gives that key: both `bkk` and `kbk` become `bkk`. Designing the key is the real skill in grouping questions.

```python
def group_codes(codes):
    groups = defaultdict(list)
    for code in codes:
        groups["".join(sorted(code))].append(code)
    return list(groups.values())
```
</details>

---

[Contents](../../README.md) · Next: [02_two_pointers](../02_two_pointers)
