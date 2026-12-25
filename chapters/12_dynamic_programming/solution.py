def brute_force(values, amount):
    if amount == 0:
        return 0
    best = -1
    for value in values:
        if value <= amount:
            rest = brute_force(values, amount - value)
            if rest != -1 and (best == -1 or rest + 1 < best):
                best = rest + 1
    return best


def fewest_vouchers(values, amount):
    unreachable = amount + 1
    fewest = [0] + [unreachable] * amount
    for target in range(1, amount + 1):
        for value in values:
            if value <= target:
                fewest[target] = min(fewest[target], fewest[target - value] + 1)
    return fewest[amount] if fewest[amount] != unreachable else -1


def count_ways(values, amount):
    ways = [1] + [0] * amount
    for value in values:
        for target in range(value, amount + 1):
            ways[target] += ways[target - value]
    return ways[amount]


def best_non_adjacent(revenue):
    skip, take = 0, 0
    for value in revenue:
        skip, take = max(skip, take), skip + value
    return max(skip, take)
