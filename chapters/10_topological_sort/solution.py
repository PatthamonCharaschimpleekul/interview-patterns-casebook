import heapq
from collections import deque
from itertools import permutations


def brute_force(count, rules):
    for order in permutations(range(count)):
        position = {task: i for i, task in enumerate(order)}
        if all(position[before] < position[after] for before, after in rules):
            return list(order)
    return []


def task_order(count, rules):
    unlocks = [[] for _ in range(count)]
    blockers = [0] * count
    for before, after in rules:
        unlocks[before].append(after)
        blockers[after] += 1
    ready = deque(task for task in range(count) if blockers[task] == 0)
    order = []
    while ready:
        task = ready.popleft()
        order.append(task)
        for later in unlocks[task]:
            blockers[later] -= 1
            if blockers[later] == 0:
                ready.append(later)
    return order if len(order) == count else []


def smallest_order(count, rules):
    unlocks = [[] for _ in range(count)]
    blockers = [0] * count
    for before, after in rules:
        unlocks[before].append(after)
        blockers[after] += 1
    ready = [task for task in range(count) if blockers[task] == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        task = heapq.heappop(ready)
        order.append(task)
        for later in unlocks[task]:
            blockers[later] -= 1
            if blockers[later] == 0:
                heapq.heappush(ready, later)
    return order if len(order) == count else []


def earliest_finish(durations, rules):
    count = len(durations)
    unlocks = [[] for _ in range(count)]
    blockers = [0] * count
    for before, after in rules:
        unlocks[before].append(after)
        blockers[after] += 1
    start = [0] * count
    ready = deque(task for task in range(count) if blockers[task] == 0)
    done = 0
    finish = 0
    while ready:
        task = ready.popleft()
        done += 1
        end = start[task] + durations[task]
        finish = max(finish, end)
        for later in unlocks[task]:
            start[later] = max(start[later], end)
            blockers[later] -= 1
            if blockers[later] == 0:
                ready.append(later)
    return finish if done == count else -1
