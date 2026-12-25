# 16 · Dijkstra: always settle the cheapest next

## The case

Flights are one-way and have a price. What is the lowest total fare from one city to another, with any number of connections? Return `-1` if there is no way.

```
flights = [(0, 1, 90), (0, 2, 20), (2, 1, 30), (1, 3, 10), (2, 3, 80)]
from 0 to 3   ->   60      (0 -> 2 -> 1 -> 3 = 20 + 30 + 10)
```

The route with the fewest flights costs 100, and the cheapest one needs three flights. [BFS](../09_bfs) minimises the number of steps, so it gives the wrong answer here.

## Start with the obvious solution

Follow every route that does not visit a city twice.

```python
def brute_force(count, flights, start, goal):
    leaving = [[] for _ in range(count)]
    for a, b, price in flights:
        leaving[a].append((b, price))
    best = [-1]

    def travel(city, spent, visited):
        if city == goal:
            if best[0] == -1 or spent < best[0]:
                best[0] = spent
            return
        for later, price in leaving[city]:
            if later not in visited:
                travel(later, spent + price, visited | {later})

    travel(start, 0, frozenset([start]))
    return best[0]
```

With flights between all pairs of cities, the number of routes grows like a factorial.

## The insight

BFS works because its queue releases cities in order of distance. With prices, a plain queue no longer does that. So replace it with something that always releases the **cheapest** city: a [heap](../07_heap).

Now the central claim. Among all cities we have a price for but have not settled, take the cheapest, say 50. **That price is final.** Any other way to get there would first pass through another unsettled city, which costs at least 50 already, and further flights cannot make it cheaper.

So the loop is: take the cheapest city, settle it, and see whether flying on from there gives its neighbours a better price.

## Watch it run

| cheapest, now final | new offers | waiting in the heap (shown sorted) |
|---|---|---|
| city 0 at 0 | city 1: 90<br>city 2: 20 | 20 (city 2), 90 (city 1) |
| city 2 at 20 | city 1: 90 improves to 50<br>city 3: 100 | 50 (city 1), 90 (city 1), 100 (city 3) |
| city 1 at 50 | city 3: 100 improves to 60 | 60 (city 3), 90 (city 1), 100 (city 3) |
| city 3 at 60 | goal reached: **60** | 90 (city 1), 100 (city 3) |

City 1 first got the price 90, which later improved to 50. The old entry stays in the heap and would be skipped as out of date.

## The code

```python
def cheapest_fare(count, flights, start, goal):
    leaving = [[] for _ in range(count)]
    for a, b, price in flights:
        leaving[a].append((b, price))
    cheapest = [float("inf")] * count
    cheapest[start] = 0
    heap = [(0, start)]
    while heap:
        spent, city = heapq.heappop(heap)
        if city == goal:
            return spent
        if spent > cheapest[city]:
            continue
        for later, price in leaving[city]:
            total = spent + price
            if total < cheapest[later]:
                cheapest[later] = total
                heapq.heappush(heap, (total, later))
    return -1
```

**About `if spent > cheapest[city]: continue`.** Python's heap cannot update an entry, so we push a better one and leave the old one behind. When the old one surfaces, we have already found something cheaper, so we ignore it. This is called *lazy deletion*.

**Why return when the city is *taken out*, not when it is first seen?** When first seen, a price is only an offer. City 3 was first offered at 100. It is final only when it comes out of the heap.

## Why it is correct, and when it is not

The argument above used one assumption: **further flights cannot make a route cheaper.** So prices must not be negative.

With a voucher that makes one flight cost -40, a city we settled at 50 might be reachable for 30 through a more expensive city we have not looked at. Dijkstra would silently return the wrong answer. For negative prices, use Bellman-Ford, the idea behind Drill B.

## Which shortest path?

| Edges | Use | Time |
|---|---|---|
| All equal | [BFS](../09_bfs) | O(V + E) |
| Different, none negative | Dijkstra | O((V + E) log V) |
| Some negative, or a limit on the number of steps | Bellman-Ford | O(V · E) |
| All pairs, few nodes | Floyd-Warshall | O(V³) |

## Cost

| | Time | Extra memory |
|---|---|---|
| Brute force | about O(V!) with all pairs connected | O(V²) |
| Dijkstra with a heap | O((V + E) log V) | O(V + E) |

The small runs connect every pair of cities. The large one has 100,000 cities and 500,000 random flights:

| n | brute force | pattern |
|---:|---:|---:|
| 7 | 0.19 ms | 0.01 ms |
| 9 | 6.53 ms | 0.01 ms |
| 100,000 | not run | 437.20 ms |

Two more cities made the brute force about 34 times slower.

## Traps

1. **Marking a city as done when you push it.** Copied from BFS, and wrong here: a better price may still arrive.
2. **Putting the city first in the tuple.** The heap sorts by the first element, so it must be the price: `(spent, city)`.
3. **Forgetting that flights are one-way.** For two-way roads, add both directions.
4. **Ignoring negative prices.** Ask, or state the assumption.

## How to recognise it

*Cheapest*, *fastest*, *least effort* between two points, where steps have **different, non-negative** costs. The cost need not be a sum: the same loop solves "minimise the largest single step", because that cannot get better by going further either.

## Say it in the interview

> "Costs differ, so BFS isn't enough. With no negative prices I'll use Dijkstra: a heap ordered by total price. The cheapest city that comes out is final, because any other way there is already at least as expensive. I skip outdated heap entries. That's V plus E, times log V."

## Drills

Run `pytest --mine chapters/16_dijkstra`.

**Drill A, `cheapest_route(count, flights, start, goal)`:** return the cities on a cheapest route, or `[]` if there is none.

<details><summary>Hint</summary>

You do not need to store whole routes. What is the least each city has to remember?
</details>

<details><summary>Solution</summary>

Each city remembers where its best price came from. Then walk back from the goal and reverse the result. The same trick recovers paths in BFS and choices in dynamic programming.

```python
def cheapest_route(count, flights, start, goal):
    leaving = [[] for _ in range(count)]
    for a, b, price in flights:
        leaving[a].append((b, price))
    cheapest = [float("inf")] * count
    cheapest[start] = 0
    came_from = [None] * count
    heap = [(0, start)]
    while heap:
        spent, city = heapq.heappop(heap)
        if spent > cheapest[city]:
            continue
        for later, price in leaving[city]:
            total = spent + price
            if total < cheapest[later]:
                cheapest[later] = total
                came_from[later] = city
                heapq.heappush(heap, (total, later))
    if cheapest[goal] == float("inf"):
        return []
    route = [goal]
    while route[-1] != start:
        route.append(came_from[route[-1]])
    return route[::-1]
```
</details>

**Drill B, `cheapest_with_limit(count, flights, start, goal, max_flights)`:** the lowest fare using at most `max_flights` flights, or `-1`.

<details><summary>Hint</summary>

Dijkstra keeps only the cheapest way into a city, but a more expensive way with fewer flights may be the one you need. Think in rounds: the best prices with at most 1 flight, then 2, then 3.
</details>

<details><summary>Solution</summary>

After round `k`, `cheapest` holds the best prices using at most `k` flights. The **copy** is essential. Without it, a price improved earlier in the same round could be used again, which would allow two flights in one round.

```python
def cheapest_with_limit(count, flights, start, goal, max_flights):
    cheapest = [float("inf")] * count
    cheapest[start] = 0
    for _ in range(max_flights):
        updated = cheapest.copy()
        for a, b, price in flights:
            updated[b] = min(updated[b], cheapest[a] + price)
        cheapest = updated
    return cheapest[goal] if cheapest[goal] != float("inf") else -1
```
</details>

---

[Contents](../../README.md) · Next: [17_trie](../17_trie)
