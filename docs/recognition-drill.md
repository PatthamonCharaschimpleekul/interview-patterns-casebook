# Recognition drill

In an interview nobody tells you which chapter the question comes from. This page trains that missing step.

Read each question and, **before opening the answer**, say three things out loud: the pattern, the reason, and the time complexity. Aim for under a minute each. You do not need to write code.

If you miss one, reread the "How to recognise it" section of that chapter and try the question again tomorrow.

## Round 1: one clear signal

**1.** Given a list of 200,000 user IDs, return the first one that appears twice.

<details><summary>Answer</summary>

[Hash map](../chapters/01_hash_map). "Seen before" is an exact match against earlier data. A set is enough. O(n).
</details>

**2.** Given daily temperatures, find the largest average over any 30 consecutive days.

<details><summary>Answer</summary>

[Sliding window](../chapters/03_sliding_window), fixed size. The largest average has the largest sum, because the length never changes. O(n).
</details>

**3.** A knight stands on a chessboard. What is the fewest moves to reach a given square?

<details><summary>Answer</summary>

[BFS](../chapters/09_bfs). Fewest moves, and every move costs the same. Squares are nodes and knight moves are edges. O(number of squares).
</details>

**4.** Packages list the packages they depend on. Print a valid installation order.

<details><summary>Answer</summary>

[Topological sort](../chapters/10_topological_sort). Remember to say what happens with a circular dependency. O(V + E).
</details>

**5.** Generate every valid arrangement of `n` pairs of parentheses, for `n <= 8`.

<details><summary>Answer</summary>

[Backtracking](../chapters/11_backtracking). "Generate every" with a tiny limit. Prune when more brackets have been closed than opened.
</details>

**6.** Keep the 10 highest bids while millions of bids stream in.

<details><summary>Answer</summary>

[Heap](../chapters/07_heap) of size 10, a **min**-heap, so the weakest of the ten is ready to be replaced. O(n log 10).
</details>

## Round 2: look-alikes

These pairs sound the same and need different tools. Explain the difference.

**7a.** All values are positive. Find the shortest contiguous run with a sum of at least `T`.
**7b.** Values may be negative. Count the contiguous runs with a sum of exactly `T`.

<details><summary>Answer</summary>

**a:** [sliding window](../chapters/03_sliding_window). With positive values, growing raises the sum and shrinking lowers it, so both edges can move forward only.

**b:** [prefix sums](../chapters/04_prefix_sums) with a dictionary. Negative values break that logic.
</details>

**8a.** Fewest coins to make an amount.
**8b.** List every combination of coins that makes the amount.

<details><summary>Answer</summary>

**a:** [dynamic programming](../chapters/12_dynamic_programming). Only a number is wanted, and subproblems repeat.

**b:** [backtracking](../chapters/11_backtracking). The output itself can be exponentially long.
</details>

**9a.** Merge overlapping meetings.
**9b.** Attend as many non-overlapping meetings as possible.
**9c.** How many rooms do all the meetings need?

<details><summary>Answer</summary>

**a:** [intervals](../chapters/08_intervals), sort by **start**. **b:** sort by **end**, greedy. **c:** sort by start plus a [heap](../chapters/07_heap) of end times. All O(n log n).
</details>

**10a.** Two numbers in an *unsorted* list that sum to `T`. Return their positions.
**10b.** Two numbers in a *sorted* list whose sum is closest to `T`, with O(1) extra memory.

<details><summary>Answer</summary>

**a:** [hash map](../chapters/01_hash_map). Sorting would lose the positions. **b:** [two pointers](../chapters/02_two_pointers). "Closest" is not an exact match, the list is sorted, and memory is limited.
</details>

## Round 3: the pattern is hidden

**11.** You have `n` ropes and need `k` equal pieces. What is the longest possible piece, in whole centimetres? Lengths go up to 10⁹.

<details><summary>Answer</summary>

[Binary search on the answer](../chapters/05_binary_search_on_answer). If length `L` works, so does every shorter one. Checking `L` is easy: sum `rope // L`. The huge range is the clue. O(n log 10⁹).

This one looks for the **last** yes instead of the first. Find the first length that *fails*, then subtract one.
</details>

**12.** People stand in a line, all looking right. A person sees everyone up to and including the first person at least as tall as they are. How many people does each one see?

<details><summary>Answer</summary>

[Monotonic stack](../chapters/06_monotonic_stack). "The first person at least as tall" is a next-greater-or-equal question, so pop on `<=`. O(n).
</details>

**13.** A string contains only `a` and `b`. Find the longest substring with equally many of each.

<details><summary>Answer</summary>

[Prefix sums](../chapters/04_prefix_sums): count `a` as +1 and `b` as -1, and find the farthest pair of equal readings. A sliding window is a trap here, because an unbalanced window can become balanced again as it grows. O(n).
</details>

**14.** You may climb 1 or 2 steps at a time, and some steps are broken. In how many ways can you reach the top?

<details><summary>Answer</summary>

[Dynamic programming](../chapters/12_dynamic_programming). `ways[i] = ways[i-1] + ways[i-2]`, and `0` for a broken step. O(n) time, and O(1) memory if you keep only two values.
</details>

**15.** Every fire on a map spreads to its neighbours each minute. When is the whole forest burning?

<details><summary>Answer</summary>

Multi-source [BFS](../chapters/09_bfs): all fires enter the queue at minute 0. O(rows × columns).
</details>

## Round 4: chapters 13 to 20

**16.** A function maps each number to one other number. Starting from 7 and applying it again and again, find the first value that repeats, with O(1) memory.

<details><summary>Answer</summary>

[Two speeds](../chapters/13_linked_list). There is no list in sight, but "each state has exactly one next state" *is* a linked list. The first value that repeats is the start of the loop. O(n).
</details>

**17.** Find the largest sum of values along any path in a binary tree. The path may start and end anywhere, and values can be negative.

<details><summary>Answer</summary>

[Binary tree](../chapters/14_binary_tree), report and record. Report upwards the best path that goes down one side. Record left + node + right. The new detail is to replace a negative side by 0. O(n).
</details>

**18.** Friend requests are accepted one at a time. After each one, report the size of the largest circle of friends.

<details><summary>Answer</summary>

[Union-find](../chapters/15_union_find) by size, which already stores the size of each group. Keep a running maximum. Almost O(n).
</details>

**19a.** The fewest train changes between two stations.
**19b.** The fastest journey between two stations, when each section takes a different time.

<details><summary>Answer</summary>

**a:** [BFS](../chapters/09_bfs), with train lines as nodes, because every change costs the same. **b:** [Dijkstra](../chapters/16_dijkstra). Times are never negative.
</details>

**20.** Given a grid of letters and 10,000 words, find which words can be traced through neighbouring cells.

<details><summary>Answer</summary>

A [trie](../chapters/17_trie) of the words plus [backtracking](../chapters/11_backtracking) on the grid. The trie stops a path as soon as no word begins that way, and it searches for all words at once.
</details>

**21.** What is the smallest number of letters to insert to turn a word into a palindrome?

<details><summary>Answer</summary>

[Grid DP](../chapters/18_grid_dp). Compare the word with its reverse: letters in the longest common subsequence can stay, and every other letter needs a partner. The answer is `n - longest_common(word, reversed)`. O(n²).
</details>

**22.** List all customers who have never placed an order.

<details><summary>Answer</summary>

[SQL](../chapters/19_sql): `LEFT JOIN` from customers with `WHERE orders.id IS NULL`, or `NOT EXISTS`. Here a `WHERE` on the right-hand table is correct, because we *want* the rows without a match.
</details>

**23.** Design a structure with insert, delete and "return a random element", all in O(1).

<details><summary>Answer</summary>

[Combine two structures](../chapters/20_lru_cache): a list for random access and a dictionary from value to position. To delete, move the last item into the gap, so nothing has to shift.
</details>

---

[Contents](../README.md)
