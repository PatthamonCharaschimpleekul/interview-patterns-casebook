import random


def is_valid(order, count, rules):
    position = {task: i for i, task in enumerate(order)}
    return sorted(order) == list(range(count)) and all(
        position[a] < position[b] for a, b in rules
    )


def test_examples(mine):
    rules = [(0, 2), (1, 2), (2, 3), (1, 4)]
    assert is_valid(mine.task_order(5, rules), 5, rules)
    assert is_valid(mine.task_order(3, []), 3, [])


def test_cycle_returns_empty(mine):
    assert mine.task_order(3, [(0, 1), (1, 2), (2, 1)]) == []
    assert mine.task_order(1, [(0, 0)]) == []


def test_duplicate_rules_are_harmless(mine):
    assert mine.task_order(2, [(1, 0), (1, 0)]) == [1, 0]


def test_agrees_with_brute_force(mine, reference):
    rng = random.Random(10)
    for _ in range(300):
        count = rng.randint(1, 5)
        rules = [
            (rng.randrange(count), rng.randrange(count))
            for _ in range(rng.randint(0, 6))
        ]
        order = mine.task_order(count, rules)
        if reference.brute_force(count, rules):
            assert is_valid(order, count, rules)
        else:
            assert order == []


def test_drill_smallest_order(mine, reference):
    rng = random.Random(100)
    for _ in range(300):
        count = rng.randint(1, 5)
        rules = [
            (rng.randrange(count), rng.randrange(count))
            for _ in range(rng.randint(0, 6))
        ]
        # permutations() yields orders smallest first, so brute force is the oracle.
        assert mine.smallest_order(count, rules) == reference.brute_force(count, rules)


def test_drill_earliest_finish(mine):
    assert mine.earliest_finish([3, 2, 4, 1], [(0, 2), (1, 2), (2, 3)]) == 8
    assert mine.earliest_finish([3, 9], []) == 9
    assert mine.earliest_finish([1, 1], [(0, 1), (1, 0)]) == -1
