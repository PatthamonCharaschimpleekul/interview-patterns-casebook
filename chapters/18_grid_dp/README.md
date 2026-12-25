# 18 · Grid DP: compare two sequences

## The case

Travellers misspell city names. To suggest the right one, a search engine measures how far apart two spellings are: the smallest number of single-letter **edits**, where an edit inserts, deletes or replaces one letter.

```
"bankok" -> "bangkok"   1   (insert g)
"pukhet" -> "phuket"    2   (insert h, delete h)
```

This number is called the *edit distance*, or Levenshtein distance.

## Start with the obvious solution

Look only at the **last letters**.

- They are equal: they cost nothing. Drop both.
- They differ: something must happen at the end. Either delete the last typed letter, insert the last letter of the city, or replace one with the other. Each costs 1 and leaves a smaller problem.

```python
def brute_force(typed, city):
    if not typed or not city:
        return len(typed) + len(city)
    if typed[-1] == city[-1]:
        return brute_force(typed[:-1], city[:-1])
    return 1 + min(
        brute_force(typed[:-1], city),
        brute_force(typed, city[:-1]),
        brute_force(typed[:-1], city[:-1]),
    )
```

If one text is empty, all that is left is to insert or delete the other one.

As in [chapter 12](../12_dynamic_programming), the recursion is the real solution, and it is only slow because it forgets. Each call can make three more.

## The insight

Every call compares *some beginning* of `typed` with *some beginning* of `city`. For lengths `m` and `n` there are only `(m + 1)(n + 1)` such pairs. That is a **grid**, and each cell needs just three neighbours.

The four questions from chapter 12:

| Question | Here |
|---|---|
| **State** | `edits[i][j]` = fewest edits to turn the first `i` letters of `typed` into the first `j` letters of `city` |
| **Transition** | equal letters: the diagonal. Otherwise 1 + the smallest of up, left and diagonal |
| **Base case** | first row and column: `j` insertions, `i` deletions |
| **Order** | row by row, so the three neighbours are ready |

In words:

```
diagonal   replace (or free, if the letters match)
up         delete a typed letter
left       insert a letter of the city
```

## Watch it run

From `tarn` to `trang`:

|  | (empty) | t | r | a | n | g |
|---|---|---|---|---|---|---|
| (empty) | 0 | 1 | 2 | 3 | 4 | 5 |
| **t** | 1 | 0 | 1 | 2 | 3 | 4 |
| **a** | 2 | 1 | 1 | 1 | 2 | 3 |
| **r** | 3 | 2 | 1 | 2 | 2 | 3 |
| **n** | 4 | 3 | 2 | 2 | 2 | **3** |

The answer is in the bottom-right corner. Check one cell yourself: row `a`, column `a`. The letters match, so it copies the diagonal.

## The code

```python
def edit_distance(typed, city):
    rows, cols = len(typed) + 1, len(city) + 1
    edits = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        edits[i][0] = i
    for j in range(cols):
        edits[0][j] = j
    for i in range(1, rows):
        for j in range(1, cols):
            if typed[i - 1] == city[j - 1]:
                edits[i][j] = edits[i - 1][j - 1]
            else:
                edits[i][j] = 1 + min(
                    edits[i - 1][j],
                    edits[i][j - 1],
                    edits[i - 1][j - 1],
                )
    return edits[-1][-1]
```

Mind the shift: row `i` stands for the first `i` letters, so its last letter is `typed[i - 1]`. The extra row and column for "no letters yet" are what make the base cases simple.

## Why it is correct

By induction over the cells. The first row and column are clearly right. For any other cell, consider the last letters.

If they differ, a best sequence of edits must delete, insert or replace at the end, and the rest is a smaller problem already solved correctly. We try all three.

If they are equal, matching them is never worse than anything else. Suppose the best solution matched `typed`'s last letter with an earlier position, or deleted it. Then we could change it to match the two last letters instead, without extra cost.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | exponential | O(m + n) |
| Grid | O(m · n) | O(m · n), or O(n) if you keep only two rows |

Two texts of length `n` with no letter in common, the worst case for the recursion:

| n | brute force | pattern |
|---:|---:|---:|
| 7 | 4.95 ms | 0.01 ms |
| 9 | 146.75 ms | 0.01 ms |
| 1,000 | not run | 135.34 ms |

For 1,000 letters the grid has a million cells. Double the length and the time goes up four times.

## Traps

1. **Off by one.** `typed[i]` instead of `typed[i - 1]`. When debugging, print the grid and compare it with a hand-made one.
2. **`[[0] * cols] * rows`.** All rows are the same list. Use a comprehension.
3. **Forgetting the base row and column.** With zeros there, inserting letters at the beginning would be free.
4. **Running the loop upwards in the one-row knapsack.** See Drill B.

## How to recognise it

*Two strings* or *two sequences*, plus *fewest edits*, *longest common*, *how many ways to match*. The state is nearly always "first `i` of one, first `j` of the other". Problems with *items and a capacity* have the same grid shape: items along one side, capacity along the other.

## Say it in the interview

> "Let edits of i, j be the distance between the first i letters and the first j. If the last letters match, I take the diagonal. Otherwise it's one plus the minimum of delete, insert and replace. The first row and column are pure insertions and deletions. It's m times n, and I can cut memory to one row if needed."

## Drills

Run `pytest --mine chapters/18_grid_dp`.

**Drill A, `longest_common(a, b)`:** the length of the longest sequence of letters that appears in both texts in the same order, not necessarily next to each other. `bangkok` and `bako` give 4.

<details><summary>Hint</summary>

It is the same grid. What do you gain when the letters match? What are your options when they do not?
</details>

<details><summary>Solution</summary>

A match extends the diagonal by one. Otherwise one of the two last letters is unused, so try dropping either. This is the idea behind `git diff`, applied to lines instead of letters.

```python
def longest_common(a, b):
    longest = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                longest[i][j] = longest[i - 1][j - 1] + 1
            else:
                longest[i][j] = max(longest[i - 1][j], longest[i][j - 1])
    return longest[-1][-1]
```
</details>

**Drill B, `best_packing(weights, values, limit)`:** each item can be packed at most once. Return the highest total value within the weight limit.

<details><summary>Hint</summary>

For each item: leave it, or take it and have less room. The grid is items × room. Can you get by with one row? If so, in which direction must you fill it?
</details>

<details><summary>Solution</summary>

`best[room - weight]` must still be the value from *before* this item. Going **downwards**, smaller rooms have not been updated yet. Going upwards, they have, and the item could be packed twice. That upward version is exactly the unlimited vouchers of chapter 12. One reversed loop separates the two problems.

```python
def best_packing(weights, values, limit):
    best = [0] * (limit + 1)
    for weight, value in zip(weights, values):
        for room in range(limit, weight - 1, -1):
            best[room] = max(best[room], best[room - weight] + value)
    return best[limit]
```
</details>

---

[Contents](../../README.md) · Next: [19_sql](../19_sql)
