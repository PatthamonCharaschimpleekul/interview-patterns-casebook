# 07 · Heap: always know the smallest

## The case

A small hotel has a list of confirmed stays as `(check_in, check_out)` days. A guest leaves on the morning of `check_out`, so the room is free for someone arriving that same day. What is the smallest number of rooms that fits everyone?

```
[(1, 4), (2, 6), (4, 7), (5, 8)]   ->   3
```

On day 5, the second, third and fourth guests are all in the hotel.

## Start with the obvious solution

The number of rooms needed is the largest number of guests present at once. The count only goes up when someone arrives, so checking each arrival day is enough.

```python
def brute_force(bookings):
    most = 0
    for check_in, _ in bookings:
        staying = sum(start <= check_in < end for start, end in bookings)
        most = max(most, staying)
    return most
```

For each arrival we scan every stay: O(n²).

## The insight

Be the receptionist. Process guests in order of arrival. For each one you need to know a single thing:

> Which occupied room becomes free **earliest**, and is it free by now?

If the earliest one is not free, no room is, so open a new one. You never need the full sorted list of check-out days. You need its minimum, again and again, while the collection keeps changing. That is exactly what a **heap** provides:

| Operation | `heapq` call | Cost |
|---|---|---|
| Look at the smallest | `heap[0]` | O(1) |
| Add | `heappush(heap, x)` | O(log n) |
| Remove the smallest | `heappop(heap)` | O(log n) |
| Replace the smallest | `heapreplace(heap, x)` | O(log n) |

### What a heap is

A heap is a plain list read as a binary tree, where the children of position `i` are at `2i + 1` and `2i + 2`. It has one rule: **a parent is never larger than its children.** So the minimum is at the top, while the rest is only loosely ordered. Adding or removing repairs one path from top to bottom, and the tree has about log₂ n levels. That is where O(log n) comes from.

## Watch it run

| guest | earliest check-out | decision | check-outs after (shown sorted) | rooms |
|---|---|---|---|---|
| 1 to 4 | none | open a new room | 4 | 1 |
| 2 to 6 | 4 | open a new room | 4, 6 | 2 |
| 4 to 7 | 4 | room free since day 4: reuse it | 6, 7 | 2 |
| 5 to 8 | 6 | open a new room | 6, 7, 8 | 3 |

## The code

```python
def rooms_needed(bookings):
    checkouts = []
    for check_in, check_out in sorted(bookings):
        if checkouts and checkouts[0] <= check_in:
            heapq.heapreplace(checkouts, check_out)
        else:
            heapq.heappush(checkouts, check_out)
    return len(checkouts)
```

`checkouts` has one entry per room that was ever opened. When a room is reused, we overwrite its check-out day and leave the size alone, so the final size is the answer.

## Why it is correct

**We never open too few rooms:** every guest gets a room that is free on arrival.

**We never open too many:** we open room number `k` only when the other `k - 1` rooms all have a check-out after today. Those `k - 1` guests arrived earlier, because of the sorting, and are still here. Together with the new guest, that makes `k` people at the same time, so any plan needs at least `k` rooms.

A method that matches a lower bound no plan can beat is optimal.

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | O(n²) | O(1) |
| Sort + heap | O(n log n) | O(n) |

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 40.13 ms | 0.21 ms |
| 4,000 | 596.58 ms | 0.91 ms |
| 100,000 | not run | 41.17 ms |

## Traps

1. **`heapq` is a min-heap.** To get the largest first, store negated values: push `-x`, then negate again when you pop.
2. **`heap[1]` is not the second smallest.** Only `heap[0]` has a guarantee. Printing a heap and expecting sorted order confuses everyone once.
3. **Ties in tuples.** `(priority, item)` compares `item` when priorities are equal, and crashes if items cannot be compared. Put a unique number in the middle: `(priority, counter, item)`.
4. **`<=` or `<` at the boundary.** Is a room free on check-out day? Here it is. Ask the interviewer.

## How to recognise it

*Top k*, *k-th largest*, *k closest*, *merge k sorted*, *minimum rooms or machines*, *always process the cheapest next*. If you need the minimum once, use `min()`. If you need everything in order, sort. If you need the minimum **repeatedly while things are added**, use a heap.

## Say it in the interview

> "I'll sort by check-in and keep a min-heap of check-out days, one per room. For each guest, if the earliest check-out is on or before their arrival, I reuse that room, otherwise I open a new one. The heap size at the end is the answer. n log n."

## Drills

Run `pytest --mine chapters/07_heap`.

**Drill A, `top_k(scores, k)`:** return the `k` largest scores, highest first, without sorting the whole list.

<details><summary>Hint</summary>

Keep a club with `k` members. When a new candidate arrives, whom do you compare them with? Which kind of heap gives you that member?
</details>

<details><summary>Solution</summary>

It feels backwards, but for the *largest* k you keep a *min*-heap: the weakest member sits at the top, ready to be replaced. This costs O(n log k) time and O(k) memory, so it also works on a stream too big to store.

```python
def top_k(scores, k):
    if k <= 0:
        return []
    heap = []
    for score in scores:
        if len(heap) < k:
            heapq.heappush(heap, score)
        elif score > heap[0]:
            heapq.heapreplace(heap, score)
    return sorted(heap, reverse=True)
```
</details>

**Drill B, `merge_feeds(feeds)`:** merge several sorted lists into one sorted list.

<details><summary>Hint</summary>

The next output is one of the front items. How many candidates are there at any moment?
</details>

<details><summary>Solution</summary>

The heap holds one front item per list. Storing which list it came from, and its position, tells us what to push next. For `N` items in `k` lists: O(N log k).

```python
def merge_feeds(feeds):
    heap = [(feed[0], which, 0) for which, feed in enumerate(feeds) if feed]
    heapq.heapify(heap)
    merged = []
    while heap:
        value, which, index = heapq.heappop(heap)
        merged.append(value)
        if index + 1 < len(feeds[which]):
            heapq.heappush(heap, (feeds[which][index + 1], which, index + 1))
    return merged
```
</details>

---

[Contents](../../README.md) · Next: [08_intervals](../08_intervals)
