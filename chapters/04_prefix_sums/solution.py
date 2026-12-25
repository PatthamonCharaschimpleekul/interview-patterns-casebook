from collections import Counter


def brute_force(changes, target):
    count = 0
    for start in range(len(changes)):
        running = 0
        for end in range(start, len(changes)):
            running += changes[end]
            if running == target:
                count += 1
    return count


def count_periods(changes, target):
    seen = Counter({0: 1})
    prefix = 0
    count = 0
    for change in changes:
        prefix += change
        count += seen[prefix - target]
        seen[prefix] += 1
    return count


def range_totals(values, queries):
    prefix = [0]
    for value in values:
        prefix.append(prefix[-1] + value)
    return [prefix[end + 1] - prefix[start] for start, end in queries]


def longest_balanced(days):
    first_seen = {0: -1}
    balance = 0
    best = 0
    for i, day in enumerate(days):
        balance += 1 if day == 1 else -1
        if balance in first_seen:
            best = max(best, i - first_seen[balance])
        else:
            first_seen[balance] = i
    return best
