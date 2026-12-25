# 12 · Dynamic programming: never solve the same thing twice

## The case

A travel site issues refunds as vouchers in fixed values, with unlimited copies of each. Refund an exact amount with the **fewest vouchers**, or return `-1` if it is impossible.

```
values = [1, 30, 40], amount = 60   ->   2   (30 + 30)
```

The natural idea is to always hand out the biggest voucher that fits. That gives 40, then twenty 1s, for a total of 21 vouchers. **Greedy fails here**, and this example is worth memorising, because you can use it to test any greedy idea about coins.

## Start with the obvious solution

Whatever the best answer is, it has a *last voucher*. We do not know which one, so try each. If the last is worth `v`, the rest is the same problem for `amount - v`.

```python
def brute_force(values, amount):
    if amount == 0:
        return 0
    best = -1
    for value in values:
        if value <= amount:
            rest = brute_force(values, amount - value)
            if rest != -1 and (best == -1 or rest + 1 < best):
                best = rest + 1
    return best
```

This is correct, and it is the hardest step of the whole pattern. The code is slow only because it forgets.

## The insight

Look at what gets computed for `amount = 5` with values `1` and `2`:

```
5 ─┬─ 4 ─┬─ 3 ─┬─ 2 ...
   │     │     └─ 1 ...
   │     └─ 2 ...
   └─ 3 ─┬─ 2 ...
         └─ 1 ...
```

`3` is solved twice, `2` three times, and it gets exponentially worse. Yet there are only **six different questions**: the best for 0, 1, 2, 3, 4 and 5.

Dynamic programming means recursion plus a memory. It applies when two things hold:

- **Optimal substructure:** the best answer is built from the best answers to smaller versions.
- **Overlapping subproblems:** the same smaller versions keep coming up.

## The four questions

Answer these on paper and the code writes itself.

| Question | Here |
|---|---|
| **State.** What does one table cell mean, in one sentence? | `fewest[t]` = fewest vouchers that total exactly `t` |
| **Transition.** How does it follow from smaller cells? | `min(fewest[t - v] + 1)` over all values `v <= t` |
| **Base case.** What is known without work? | `fewest[0] = 0` |
| **Order.** Are smaller cells ready when needed? | Fill `t` from 1 up to `amount` |

If you get stuck, the state is nearly always the culprit. Rewrite that sentence until the transition becomes obvious.

## Watch it run

A small version: `values = [1, 3, 4]`, `amount = 6`.

| t | options by last voucher | fewest[t] |
|---|---|---|
| 0 | nothing to pay | 0 |
| 1 | last is 1: 1 + fewest[0] = 1 | **1** |
| 2 | last is 1: 1 + fewest[1] = 2 | **2** |
| 3 | last is 1: 1 + fewest[2] = 3<br>last is 3: 1 + fewest[0] = 1 | **1** |
| 4 | last is 1: 1 + fewest[3] = 2<br>last is 3: 1 + fewest[1] = 2<br>last is 4: 1 + fewest[0] = 1 | **1** |
| 5 | last is 1: 1 + fewest[4] = 2<br>last is 3: 1 + fewest[2] = 3<br>last is 4: 1 + fewest[1] = 2 | **2** |
| 6 | last is 1: 1 + fewest[5] = 3<br>last is 3: 1 + fewest[3] = 2<br>last is 4: 1 + fewest[2] = 3 | **2** |

Greedy would pay 4 + 1 + 1, three vouchers. The table finds 3 + 3.

## The code

```python
def fewest_vouchers(values, amount):
    unreachable = amount + 1
    fewest = [0] + [unreachable] * amount
    for target in range(1, amount + 1):
        for value in values:
            if value <= target:
                fewest[target] = min(fewest[target], fewest[target - value] + 1)
    return fewest[amount] if fewest[amount] != unreachable else -1
```

**Why `amount + 1` for "unreachable"?** No real answer needs more than `amount` vouchers, since each is worth at least 1. So `amount + 1` behaves like infinity in every `min`, while everything stays an integer.

## Top-down or bottom-up

You can also keep the recursion and add a cache:

```python
from functools import lru_cache

def fewest_vouchers(values, amount):
    @lru_cache(maxsize=None)
    def best(left):
        if left == 0:
            return 0
        options = [best(left - v) for v in values if v <= left]
        return min(options, default=float("inf")) + 1

    answer = best(amount)
    return answer if answer != float("inf") else -1
```

It has the same complexity and is often easier to reach in an interview. The drawback in Python is the recursion limit of about 1,000 calls: `values = [1]` with `amount = 10_000` crashes. The table has no such problem. A good plan is to think top-down and submit bottom-up.

## Why it is correct

By induction on `t`. `fewest[0] = 0` is right. Assume every cell below `t` is right. A best payment for `t` has some last voucher `v`. The others total `t - v`, and there must be `fewest[t - v]` of them: with fewer we would have contradicted that cell, and with more we could swap in the better payment. The transition tries every `v`, so it finds this one.

## Cost

With `k` voucher values:

| | Time | Extra memory |
|---|---|---|
| Brute force | exponential | O(amount) |
| Dynamic programming | O(amount · k) | O(amount) |

| n | brute force | pattern |
|---:|---:|---:|
| 20 | 5.88 ms | 0.01 ms |
| 28 | 424.48 ms | 0.02 ms |
| 100,000 | not run | 20.58 ms |

Adding 8 to the amount made the brute force about 72 times slower. The table hardly noticed.

## Traps

1. **Trusting greedy.** It is right for some sets, such as 1, 5, 10, 25, and wrong for others. Prove it or do not use it.
2. **A vague state.** "`dp[i]` is the answer for `i`" is not a definition. Exactly `i`? At most `i`? Using the first `i` items? Each leads to different code.
3. **Returning the sentinel.** Convert "unreachable" to `-1` at the end.
4. **Loop order when counting.** See Drill A.

## How to recognise it

*Fewest*, *most*, *how many ways*, *is it possible*, where choices build on each other and only a **number** is wanted, not a list of every solution. If you can write a brute-force recursion whose arguments take few distinct values, you already have a DP.

## Say it in the interview

> "Greedy fails for values like 1, 30, 40. Let fewest of t be the fewest vouchers totalling exactly t. The last voucher is some v, so it's one plus fewest of t minus v, minimised over v. Base case zero, fill upwards. Amount times the number of values."

## Drills

Run `pytest --mine chapters/12_dynamic_programming`.

**Drill A, `count_ways(values, amount)`:** how many different combinations make the amount? `1 + 2` and `2 + 1` are the same combination.

<details><summary>Hint</summary>

Try both loop orders on `values = [1, 2]`, `amount = 3`. One gives 2 and the other gives 3. Which counts orders, and which counts combinations?
</details>

<details><summary>Solution</summary>

With **values on the outside**, all the 1s are placed before any 2, so each combination is built in only one order. With amounts on the outside, `1 + 2` and `2 + 1` are counted separately.

```python
def count_ways(values, amount):
    ways = [1] + [0] * amount
    for value in values:
        for target in range(value, amount + 1):
            ways[target] += ways[target - value]
    return ways[amount]
```
</details>

**Drill B, `best_non_adjacent(revenue)`:** choose days to run a promotion for the highest total revenue, but never two days in a row. Revenue is never negative.

<details><summary>Hint</summary>

After each day, keep two numbers: the best total if you skipped that day, and the best if you took it.
</details>

<details><summary>Solution</summary>

Each day depends only on the day before, so two variables replace the whole table. The simultaneous assignment matters: both right-hand sides use *yesterday's* values.

```python
def best_non_adjacent(revenue):
    skip, take = 0, 0
    for value in revenue:
        skip, take = max(skip, take), skip + value
    return max(skip, take)
```
</details>

---

[Contents](../../README.md) · Next: [13_linked_list](../13_linked_list)
