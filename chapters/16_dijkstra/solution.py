import heapq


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


def cheapest_with_limit(count, flights, start, goal, max_flights):
    cheapest = [float("inf")] * count
    cheapest[start] = 0
    for _ in range(max_flights):
        updated = cheapest.copy()
        for a, b, price in flights:
            updated[b] = min(updated[b], cheapest[a] + price)
        cheapest = updated
    return cheapest[goal] if cheapest[goal] != float("inf") else -1
