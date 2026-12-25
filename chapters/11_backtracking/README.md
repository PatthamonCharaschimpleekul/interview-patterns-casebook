# 11 · Backtracking: try, recurse, undo

## The case

The gift card returns one last time. The customer will buy **any number** of activities, each at most once, but wants to spend the balance exactly. List every distinct combination of prices. All prices are positive, and so is the budget.

```
prices = [10, 20, 10, 30, 50], budget = 60   ->   [[10, 20, 30], [10, 50]]
```

There are two activities priced 10, but `[10, 50]` should be listed only once.

## Start with the obvious solution

Each activity is either in or out, so there are 2ⁿ selections. Count through them in binary, where bit `i` says whether activity `i` is included.

```python
def brute_force(prices, budget):
    found = set()
    for mask in range(1 << len(prices)):
        chosen = [p for i, p in enumerate(prices) if mask >> i & 1]
        if sum(chosen) == budget:
            found.add(tuple(sorted(chosen)))
    return sorted(list(combo) for combo in found)
```

At 20 items that is a million selections. At 40 it is a trillion.

The question asks for *all* combinations, and there can be exponentially many of them, so no method is fast on every input. What we can do is stop wasting time on hopeless ones.

## The insight

Build the combination one item at a time, as a tree of decisions. As soon as a partial choice cannot lead anywhere, abandon the whole branch. That is called **pruning**.

Every backtracking solution has the same three beats:

```python
choose()      # add an item
explore()     # solve the rest
unchoose()    # remove it, so the next option starts clean
```

Then ask what allows us to prune. Sorting the prices gives us two chances:

1. **Too expensive.** If this price is over the remaining budget, so is every later one. `break`.
2. **Duplicates.** If this price equals the previous one *at the same level*, it would start an identical set of combinations. `continue`.

## Watch it run

Sorted prices are `[10, 10, 20, 30, 50]`. Indentation shows the depth.

```
choose 10 -> [10], 50 left
  choose 10 -> [10, 10], 40 left
    choose 20 -> [10, 10, 20], 20 left
      30: over the 20 left, stop this level
    choose 30 -> [10, 10, 30], 10 left
      50: over the 10 left, stop this level
    50: over the 40 left, stop this level
  choose 20 -> [10, 20], 30 left
    choose 30 -> [10, 20, 30], 0 left   FOUND
    50: over the 30 left, stop this level
  choose 30 -> [10, 30], 20 left
    50: over the 20 left, stop this level
  choose 50 -> [10, 50], 0 left   FOUND
10: same as its sibling, skip
choose 20 -> [20], 40 left
  choose 30 -> [20, 30], 10 left
    50: over the 10 left, stop this level
  50: over the 40 left, stop this level
choose 30 -> [30], 30 left
  50: over the 30 left, stop this level
choose 50 -> [50], 10 left
```

The brute force checks 2⁵ = 32 selections here.

## The code

```python
def spend_exactly(prices, budget):
    prices = sorted(prices)
    found = []
    chosen = []

    def explore(start, left):
        if left == 0:
            found.append(chosen.copy())
            return
        for i in range(start, len(prices)):
            if prices[i] > left:
                break
            if i > start and prices[i] == prices[i - 1]:
                continue
            chosen.append(prices[i])
            explore(i + 1, left - prices[i])
            chosen.pop()

    explore(0, budget)
    return found
```

### The duplicate rule, slowly

```python
if i > start and prices[i] == prices[i - 1]:
    continue
```

At one level we are choosing *the next item*. Picking the first `10` or the second `10` as the next item gives the same results, so we use only the first.

But using **both** tens must stay legal. That happens on different levels: after we choose the first `10`, the recursive call has `start` pointing at the second, so `i == start` and the rule does not apply. The condition `i > start` means "skip repeats among siblings, allow them between parent and child".

### Why `chosen.copy()`

There is only one `chosen` list, and it keeps changing. Storing `chosen` itself would store a reference to it, and every result would end up as the same empty list.

## Why it is correct

*Every valid combination is found:* write it in sorted order, always using the earliest copy of equal prices. The search can follow exactly that path, and neither pruning rule cuts it. The remaining budget is never exceeded, and we never skip a first copy.

*None is found twice:* at each level, sibling branches start with different prices, so two different paths spell two different sorted lists.

## Cost

The worst case is O(2ⁿ · n): exponentially many combinations, each copied in O(n). The recursion is at most `n` deep. Pruning does not improve the worst case, but it can transform typical ones. Here the prices are `1..n` with a budget of 20:

| n | brute force | pattern |
|---:|---:|---:|
| 16 | 46.75 ms | 0.07 ms |
| 20 | 895.29 ms | 0.07 ms |
| 40 | not run | 0.08 ms |

The pattern hardly slows down, because prices above 20 are cut off at once.

## Traps

1. **Forgetting to undo.** Every `append` needs a `pop` on the way back.
2. **Storing the list without copying.** All your results come out empty.
3. **`i > 0` instead of `i > start`** in the duplicate rule. That forbids using both tens at all.
4. **Using this when only a count or a minimum is asked.** If you do not need the actual combinations, [dynamic programming](../12_dynamic_programming) is usually far faster.

## How to recognise it

*All combinations*, *all permutations*, *every way to*, *generate*, *sudoku*, *queens*. A small limit such as `n <= 20` is a strong hint that exponential time is expected.

## Say it in the interview

> "We need to list all combinations, so it's exponential in the worst case. I'll sort and backtrack: choose a price, recurse with the reduced budget, then undo. Sorting lets me stop when a price is too large and skip equal siblings to avoid duplicates."

## Drills

Run `pytest --mine chapters/11_backtracking`.

**Drill A, `all_subsets(items)`:** return every subset of a list of distinct items, in any order.

<details><summary>Hint</summary>

For each item there are two branches: without it and with it.
</details>

<details><summary>Solution</summary>

This is the purest form of the pattern. The tree has 2ⁿ leaves, one per subset.

```python
def all_subsets(items):
    found = []
    chosen = []

    def explore(i):
        if i == len(items):
            found.append(chosen.copy())
            return
        explore(i + 1)
        chosen.append(items[i])
        explore(i + 1)
        chosen.pop()

    explore(0)
    return found
```
</details>

**Drill B, `all_routes(cities)`:** return every order in which the distinct cities can be visited.

<details><summary>Hint</summary>

Order matters now, so each step may pick *any* unused city, not only later ones. How do you know which are unused?
</details>

<details><summary>Solution</summary>

There are two things to undo here, the route and the `used` flag. Undo them in reverse order of doing them.

```python
def all_routes(cities):
    found = []
    route = []
    used = [False] * len(cities)

    def explore():
        if len(route) == len(cities):
            found.append(route.copy())
            return
        for i, city in enumerate(cities):
            if used[i]:
                continue
            used[i] = True
            route.append(city)
            explore()
            route.pop()
            used[i] = False

    explore()
    return found
```
</details>

---

[Contents](../../README.md) · Next: [12_dynamic_programming](../12_dynamic_programming)
