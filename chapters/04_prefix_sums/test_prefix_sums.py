import random


def test_examples(mine):
    assert mine.count_periods([3, -1, 2, -2, 4], 2) == 4
    assert mine.count_periods([], 0) == 0


def test_zero_target(mine):
    assert mine.count_periods([0, 0, 0], 0) == 6
    assert mine.count_periods([5], 0) == 0


def test_matches_brute_force(mine, reference):
    rng = random.Random(4)
    for _ in range(500):
        changes = [rng.randint(-4, 4) for _ in range(rng.randint(0, 12))]
        target = rng.randint(-6, 6)
        assert mine.count_periods(changes, target) == reference.brute_force(changes, target)


def test_drill_range_totals(mine):
    assert mine.range_totals([5, 2, 7, 1], [(0, 3), (1, 2), (2, 2)]) == [15, 9, 7]


def test_drill_longest_balanced(mine):
    assert mine.longest_balanced([0, 1, 1, 0, 1, 1, 1]) == 4
    assert mine.longest_balanced([1, 1]) == 0
    assert mine.longest_balanced([0, 1]) == 2
