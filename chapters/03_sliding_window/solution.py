def brute_force(cities):
    best = 0
    for start in range(len(cities)):
        for end in range(start, len(cities)):
            window = cities[start:end + 1]
            if len(set(window)) == len(window):
                best = max(best, len(window))
    return best


def longest_distinct_run(cities):
    last_seen = {}
    left = 0
    best = 0
    for right, city in enumerate(cities):
        if city in last_seen:
            left = max(left, last_seen[city] + 1)
        last_seen[city] = right
        best = max(best, right - left + 1)
    return best


def best_k_days(revenue, k):
    if k <= 0 or k > len(revenue):
        return None
    window = sum(revenue[:k])
    best = window
    for right in range(k, len(revenue)):
        window += revenue[right] - revenue[right - k]
        best = max(best, window)
    return best


def shortest_run_reaching(bookings, target):
    left = 0
    window = 0
    best = None
    for right, count in enumerate(bookings):
        window += count
        while window >= target and left <= right:
            length = right - left + 1
            best = length if best is None else min(best, length)
            window -= bookings[left]
            left += 1
    return best
