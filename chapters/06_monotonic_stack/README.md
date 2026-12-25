# 06 · Monotonic stack: settle everyone who was waiting

## The case

A price tracker records one hotel's price per day. For each day, answer: **how many days until the price is higher than today's?** Use `0` if it never happens.

```
prices = [70, 60, 65, 50, 80]   ->   [4, 1, 2, 1, 0]
```

On day 2 the price is 65, and it first exceeds that on day 4, so the answer is 2.

## Start with the obvious solution

From each day, walk forward until something is higher.

```python
def brute_force(prices):
    waits = []
    for i in range(len(prices)):
        wait = 0
        for j in range(i + 1, len(prices)):
            if prices[j] > prices[i]:
                wait = j - i
                break
        waits.append(wait)
    return waits
```

If prices keep falling, every walk reaches the end. That is O(n²).

## The insight

Turn the question around. Instead of each day searching *forward* for its answer, let each new price look *back* and settle every day that was waiting for it.

Imagine a queue of people waiting for a higher price. Today's price of 65 arrives. Who can go home? Everyone with a lower price. Now look at who is left waiting: their prices only go down from oldest to newest. If a newer waiting day were higher than an older one, it would already have settled the older one.

That gives two facts:

- The lowest waiting price is always the **most recent** one, at the top of a stack.
- We can stop popping as soon as the top is not lower, because everything beneath it is at least as high.

## Watch it run

| day | price | settled today | prices still waiting (bottom to top) |
|---|---|---|---|
| 0 | 70 | nobody | 70 |
| 1 | 60 | nobody | 70 60 |
| 2 | 65 | day 1 waited 1 | 70 65 |
| 3 | 50 | nobody | 70 65 50 |
| 4 | 80 | day 3 waited 1, day 2 waited 2, day 0 waited 4 | 80 |

Day 4 settles three days in one go. The waiting prices always read from high to low.

## The code

```python
def days_until_higher(prices):
    waits = [0] * len(prices)
    waiting = []
    for today, price in enumerate(prices):
        while waiting and prices[waiting[-1]] < price:
            day = waiting.pop()
            waits[day] = today - day
        waiting.append(today)
    return waits
```

The stack stores **positions**, not prices. The answer is a distance, and the price is one lookup away.

## Why it is correct

Invariant: *the stack holds exactly the days that have not seen a higher price yet, and their prices never increase from bottom to top.*

When today's price arrives, the unsettled days with a lower price form a block at the top of the stack. The loop pops exactly that block. For each popped day, today is the *first* higher price, because an earlier one would have popped it already. Days still on the stack at the end never saw a higher price, and their answer stays `0`.

## Why it is O(n) despite the nested loop

Count pushes and pops, not loops. Each day is pushed once and popped at most once, so there are at most `2n` stack operations in total. One day may do a lot of popping, but only because earlier days did none.

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Monotonic stack | O(n) | O(n) |

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 10.93 ms | 0.05 ms |
| 4,000 | 167.09 ms | 0.18 ms |
| 100,000 | not run | 5.07 ms |

## Traps

1. **`<` or `<=`?** "Higher" is strict, so equal prices keep waiting and we pop on `<`. For "higher or equal", pop on `<=`. Test with `[50, 50, 60]`.
2. **`prices[waiting[-1]]` on an empty stack.** Check `while waiting and ...` first. The order matters, because `and` stops early.
3. **Wrong direction.** To find the next *lower* value, flip the comparison. Do not memorise "increasing" or "decreasing". Ask: *whom does the new item settle?*

## How to recognise it

*Next greater*, *previous smaller*, *how long until*, *span*, *visible from*, *largest rectangle*. The general signal is that each item is waiting for the first later item that beats it.

A plain stack, without the ordering, solves matching and nesting questions, where the most recent open thing must close first. Drill A is one.

## Say it in the interview

> "I'll keep a stack of days still waiting for a higher price. When a new price comes in, it settles every lower price on top of the stack. The stack stays in decreasing order, so I can stop at the first one that's not lower. Each day is pushed and popped at most once, so it's linear."

## Drills

Run `pytest --mine chapters/06_monotonic_stack`.

**Drill A, `brackets_match(text)`:** are all `()`, `[]` and `{}` correctly nested? Ignore other characters.

<details><summary>Hint</summary>

A closing bracket must match the most recent open one. There are three ways to fail. Name all three before coding.
</details>

<details><summary>Solution</summary>

The three failures are the wrong type `(]`, a closer with nothing open `)`, and something left open `(`. The final `return not stack` handles the last one, which people often forget.

```python
def brackets_match(text):
    closes = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in closes:
            if not stack or stack.pop() != closes[char]:
                return False
        elif char in "([{":
            stack.append(char)
    return not stack
```
</details>

**Drill B, `largest_rectangle(heights)`:** bars of width 1 stand side by side. Return the area of the largest rectangle that fits inside them. This one is hard, so give it an honest 30 minutes.

<details><summary>Hint</summary>

Fix a bar as the *shortest* bar of the rectangle. How far can it stretch left and right? Those limits are the nearest lower bars on each side.
</details>

<details><summary>Solution</summary>

When a bar is popped, the current bar `i` is its limit on the right, and the new top of the stack is its limit on the left. The extra `0` at the end acts as a final low bar that forces everything off the stack.

With equal heights, the first ones popped get a width that is too small, but the last of the equal bars gets the full width, so the maximum is still right.

```python
def largest_rectangle(heights):
    best = 0
    stack = []
    for i, height in enumerate(heights + [0]):
        while stack and heights[stack[-1]] >= height:
            top = heights[stack.pop()]
            left = stack[-1] + 1 if stack else 0
            best = max(best, top * (i - left))
        stack.append(i)
    return best
```
</details>

---

[Contents](../../README.md) · Next: [07_heap](../07_heap)
