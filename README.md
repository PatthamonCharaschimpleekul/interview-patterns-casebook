# Interview Patterns Casebook

[![tests](https://github.com/PatthamonCharaschimpleekul/interview-patterns-casebook/actions/workflows/tests.yml/badge.svg)](https://github.com/PatthamonCharaschimpleekul/interview-patterns-casebook/actions/workflows/tests.yml)

Twenty coding-interview patterns, each taught as a case study. Every chapter starts from a small travel-industry problem, solves it the slow way, finds the insight that makes it fast, and proves that the fast way is right.

The aim is not to recognise answers. It is to be able to write them on an empty screen.

- **20 lessons** with a step-by-step trace, a correctness argument, measured timings and common traps
- **65 exercises**, each with an empty starter and automatic checks
- **23 unlabelled questions** for practising the choice of pattern
- **Python and SQL**, standard library only (`pytest` for the checks)

## Contents

### Part 1: the core

| # | Pattern | Case | Use it when you hear | Time |
|---|---|---|---|---|
| 01 | [Hash map](chapters/01_hash_map) | Spend a gift card on two activities | "seen before", exact pair, counts, grouping | O(n) |
| 02 | [Two pointers](chapters/02_two_pointers) | Best pair within a budget | sorted input, pairs, O(1) memory | O(n) |
| 03 | [Sliding window](chapters/03_sliding_window) | Longest trip streak without a repeat | longest or shortest *contiguous* run | O(n) |
| 04 | [Prefix sums](chapters/04_prefix_sums) | Net bookings that hit a target | range sums, exactly k, negative values | O(n) |
| 05 | [Binary search on the answer](chapters/05_binary_search_on_answer) | Smallest shuttle that works | minimise a capacity, speed or maximum | O(n log S) |
| 06 | [Monotonic stack](chapters/06_monotonic_stack) | Days until a higher price | next greater, previous smaller | O(n) |
| 07 | [Heap](chapters/07_heap) | Fewest hotel rooms | top k, repeated minimum | O(n log n) |
| 08 | [Intervals](chapters/08_intervals) | Runway closures | overlaps, bookings, free slots | O(n log n) |
| 09 | [BFS](chapters/09_bfs) | Shortest way to the gate | fewest steps, spreading | O(V + E) |
| 10 | [Topological sort](chapters/10_topological_sort) | Trip preparation order | prerequisites, dependencies | O(V + E) |
| 11 | [Backtracking](chapters/11_backtracking) | Every way to spend a balance | generate all, tiny limits | exponential |
| 12 | [Dynamic programming](chapters/12_dynamic_programming) | Refund with the fewest vouchers | fewest, most, how many ways | O(amount · k) |

### Part 2: structures, graphs and full-stack topics

| # | Pattern | Case | Use it when you hear | Time |
|---|---|---|---|---|
| 13 | [Linked list](chapters/13_linked_list) | Redirects that go in circles | cycle, middle, reverse, merge | O(n) |
| 14 | [Binary tree](chapters/14_binary_tree) | Longest trip on a branching railway | anything with a `root` | O(n) |
| 15 | [Union-find](chapters/15_union_find) | When are all cities connected? | same group, merging over time | almost O(n) |
| 16 | [Dijkstra](chapters/16_dijkstra) | Cheapest fare with connections | cheapest path, unequal costs | O((V + E) log V) |
| 17 | [Trie](chapters/17_trie) | Search box suggestions | prefix, autocomplete | O(length) per lookup |
| 18 | [Grid DP](chapters/18_grid_dp) | Misspelled city names | two strings, items and a capacity | O(m · n) |
| 19 | [SQL](chapters/19_sql) | Revenue dashboard | every, per, top of each group | one query |
| 20 | [LRU cache](chapters/20_lru_cache) | Keep recent pages in memory | design, all operations O(1) | O(1) |

Then: [Recognition drill](docs/recognition-drill.md).

## Quick start

```bash
git clone https://github.com/PatthamonCharaschimpleekul/interview-patterns-casebook
cd interview-patterns-casebook
pip install pytest                      # needs Python 3.10 or newer

pytest                                  # checks the finished solutions
pytest --mine chapters/01_hash_map      # checks YOUR code in starter.py
python tools/bench.py 01                # times brute force against the pattern
```

Each chapter folder contains:

| File | Purpose |
|---|---|
| `README.md` | The lesson |
| `starter.py` | Empty functions for you to fill in |
| `solution.py` | Finished code, including the brute force |
| `test_*.py` | Examples, edge cases, and random inputs compared with a slow but obviously correct answer |

## How to study a chapter

Reading a solution feels like learning. It mostly builds recognition, and an interview tests recall. So the order matters.

1. **Read only "The case".** Close the page and explain the problem in your own words.
2. **Try for 20 minutes** in `starter.py`. A brute force counts. Being stuck is useful, because it shows you exactly which idea was missing.
3. **Read the lesson** until the insight makes sense. Follow the trace with a pen.
4. **Close it and write the code from memory.** Run `pytest --mine`. If you get stuck, read, close, and *start again from an empty function*.
5. **Say the interview answer out loud.** If you cannot explain why it is correct, you have memorised it, not understood it.
6. **Do the drills.** They use the same idea in a different shape.
7. **Return after 1, 3 and 7 days** and write the main function again from nothing. These short repeats matter more than new chapters.

To reset a chapter: `git checkout chapters/01_hash_map/starter.py`.

### A three-week plan

| Days | Work |
|---|---|
| 1 to 3 | Chapters 01 to 04, the most common group |
| 4 to 5 | Chapters 05 and 06 |
| 6 | Rewrite 01 to 06 from memory, nothing new |
| 7 to 8 | Chapters 07 and 08 |
| 9 to 10 | Chapters 09 and 10 |
| 11 to 12 | Chapters 11 and 12 |
| 13 | [Recognition drill](docs/recognition-drill.md), rounds 1 to 3 |
| 14 | Two unseen problems on any practice site, 45 minutes each, talking out loud |
| 15 to 16 | Chapters 13 and 14 |
| 17 to 18 | Chapters 15 and 16 |
| 19 | Chapters 17 and 18 |
| 20 | Chapters 19 and 20 |
| 21 | Recognition drill, round 4, then rewrite your three weakest |

Two weeks are enough for Part 1. Only three days left? Do 01, 03, 09 and 12, then the recognition drill. For a full-stack role, add 19.

## Choosing a pattern

### Step 1: let the limits speak

The input size tells you which complexity is expected. Plain Python manages roughly 10⁷ simple steps per second, and time limits are often several seconds.

| Largest n | You can afford | Think of |
|---|---|---|
| 10 to 11 | O(n!) | trying all orders |
| 20 to 22 | O(2ⁿ) | [backtracking](chapters/11_backtracking) |
| 200 to 300 | O(n³) | DP over ranges |
| 3,000 | O(n²) | DP over pairs, all pairs |
| 10⁵ to 10⁶ | O(n log n) or O(n) | sort, [heap](chapters/07_heap), [hash map](chapters/01_hash_map), [window](chapters/03_sliding_window), [stack](chapters/06_monotonic_stack) |
| 10⁹ and more | O(log n) or a formula | [binary search on the answer](chapters/05_binary_search_on_answer) |

### Step 2: ask what the question wants

```mermaid
flowchart TD
    A{What is asked?} -->|Every solution| B[Backtracking]
    A -->|An order with prerequisites| C[Topological sort]
    A -->|A shortest path| D0{Do all steps cost the same?}
    D0 -->|Yes| D[BFS]
    D0 -->|No, but never negative| D1[Dijkstra]
    A -->|Who is connected, as links arrive| Q[Union-find]
    A -->|Words sharing a prefix| R[Trie]
    A -->|Two strings compared| S[Grid DP]
    A -->|About a contiguous run| E{Can values be negative?}
    E -->|No, or it is not about sums| F[Sliding window]
    E -->|Yes, or exactly k| G[Prefix sums]
    A -->|About time ranges| H[Sort intervals]
    A -->|A pair| I{Sorted?}
    I -->|Yes| J[Two pointers]
    I -->|No| K[Hash map]
    A -->|Next larger or smaller item| L[Monotonic stack]
    A -->|Top k, or the minimum again and again| M[Heap]
    A -->|Smallest value that works| N{If X works, does X+1?}
    N -->|Yes| O[Binary search on the answer]
    N -->|No| P[Dynamic programming]
    A -->|Best total or number of ways| P
```

The chart gives a first guess, not a verdict. Test the guess on the example before you code.

### Step 3: if nothing fits

- Write the brute force, then ask **what it computes more than once**. The repeated work names the tool.
- Ask **what sorting would give you**.
- Look for **information in the statement you have not used**: sorted, positive, distinct, small limits.

## A 45-minute interview

| Minutes | Do | Say |
|---|---|---|
| 0 to 5 | Restate the problem and ask about edge cases | "Can it be empty? Can values repeat or be negative? What do I return if there's no answer?" |
| 5 to 10 | Brute force and its cost, in words | "The direct way is quadratic. For n of 100,000 that's too slow." |
| 10 to 15 | The insight, checked by hand on an example | "The partner is fixed, so I only need a lookup." |
| 15 to 30 | Write the code, naming things clearly | Explain *why*, not what each line does |
| 30 to 38 | Trace your code with a small input, then edge cases | "With one item the loop doesn't run, so we return None." |
| 38 to 45 | Complexity, and what you would improve | "Linear time, linear memory." |

If you are stuck, say what you are considering and why it fails. A silent minute tells the interviewer nothing. In a timed test without an interviewer, submit a correct brute force before optimising, since many platforms give partial credit.

### Check before you submit

- [ ] Empty input, and a single item
- [ ] All items equal
- [ ] No answer exists
- [ ] Zero and negative values, if allowed
- [ ] First and last positions
- [ ] `<` or `<=`, checked with an equal case
- [ ] The caller's input is not modified by accident

## Reading input on test platforms

Platforms such as HackerRank often give you a function to complete, and then you only return the answer. Some problems use raw standard input instead. This handles most of them:

```python
import sys

def main():
    data = sys.stdin.read().split()
    n, budget = int(data[0]), int(data[1])
    prices = list(map(int, data[2:2 + n]))
    print(solve(prices, budget))

main()
```

- `sys.stdin.read()` once is much faster than calling `input()` 100,000 times.
- For many lines of output, collect them and print once: `print("\n".join(map(str, answers)))`.
- Remove debug prints. They count as output and make a correct answer fail.

## Python toolbox

| Need | Use | Watch out |
|---|---|---|
| Count things | `Counter(items)` | A missing key gives `0`, with no error |
| Group things | `defaultdict(list)` | Reading a missing key creates it |
| Queue | `deque`, `append`, `popleft` | `list.pop(0)` is O(n) |
| Min-heap | `heapq` | Only `heap[0]` is guaranteed |
| Sort by a rule | `sorted(items, key=lambda x: (-x[1], x[0]))` | A minus sign reverses numbers only |
| Search a sorted list | `bisect_left(a, x)` | The list must already be sorted |
| Remember results | `@lru_cache(maxsize=None)` | Arguments must be hashable |
| Infinity | `float("inf")` | Prints as `inf` if you forget to replace it |
| 2D grid | `[[0] * cols for _ in range(rows)]` | `[[0] * cols] * rows` repeats *one* row |

## About the timings

The tables come from `tools/bench.py`, run on Python 3.13 on a shared cloud machine. Your numbers will differ. Look at how the time **grows** as `n` grows, not at the absolute values. Inputs are chosen to show the slow method at its worst.

## About this repo

Written by Patthamon Charaschimpleekul together with Claude (Anthropic), one pull request per chapter. Problems are retold in our own words around classic, widely known techniques. Found a mistake? Please open an issue.
