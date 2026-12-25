from collections import Counter, defaultdict


def brute_force(prices, budget):
    for j in range(len(prices)):
        for i in range(j):
            if prices[i] + prices[j] == budget:
                return i, j
    return None


def first_pair(prices, budget):
    first_seen = {}
    for j, price in enumerate(prices):
        need = budget - price
        if need in first_seen:
            return first_seen[need], j
        first_seen.setdefault(price, j)
    return None


def count_pairs(prices, budget):
    seen = Counter()
    total = 0
    for price in prices:
        total += seen[budget - price]
        seen[price] += 1
    return total


def group_codes(codes):
    groups = defaultdict(list)
    for code in codes:
        groups["".join(sorted(code))].append(code)
    return list(groups.values())
