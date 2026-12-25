def brute_force(prices, budget):
    best = None
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            total = prices[i] + prices[j]
            if total <= budget and (best is None or total > best):
                best = total
    return best


def best_pair_total(prices, budget):
    left, right = 0, len(prices) - 1
    best = None
    while left < right:
        total = prices[left] + prices[right]
        if total > budget:
            right -= 1
        else:
            if best is None or total > best:
                best = total
            left += 1
    return best


def count_affordable_pairs(prices, budget):
    left, right = 0, len(prices) - 1
    count = 0
    while left < right:
        if prices[left] + prices[right] > budget:
            right -= 1
        else:
            count += right - left
            left += 1
    return count


def dedupe_sorted(values):
    write = 0
    for value in values:
        if write == 0 or value != values[write - 1]:
            values[write] = value
            write += 1
    return write
