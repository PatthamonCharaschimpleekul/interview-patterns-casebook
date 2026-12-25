def days_needed(groups, capacity):
    days = 1
    load = 0
    for size in groups:
        if load + size > capacity:
            days += 1
            load = 0
        load += size
    return days


def brute_force(groups, days):
    capacity = max(groups)
    while days_needed(groups, capacity) > days:
        capacity += 1
    return capacity


def min_capacity(groups, days):
    low, high = max(groups), sum(groups)
    while low < high:
        mid = (low + high) // 2
        if days_needed(groups, mid) <= days:
            high = mid
        else:
            low = mid + 1
    return low


def first_at_least(values, target):
    low, high = 0, len(values)
    while low < high:
        mid = (low + high) // 2
        if values[mid] >= target:
            high = mid
        else:
            low = mid + 1
    return low


def min_review_speed(piles, hours):
    low, high = 1, max(piles)
    while low < high:
        speed = (low + high) // 2
        needed = sum((pile + speed - 1) // speed for pile in piles)
        if needed <= hours:
            high = speed
        else:
            low = speed + 1
    return low
