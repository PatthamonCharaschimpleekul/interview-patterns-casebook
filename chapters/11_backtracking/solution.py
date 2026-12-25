def brute_force(prices, budget):
    found = set()
    for mask in range(1 << len(prices)):
        chosen = [p for i, p in enumerate(prices) if mask >> i & 1]
        if sum(chosen) == budget:
            found.add(tuple(sorted(chosen)))
    return sorted(list(combo) for combo in found)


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
