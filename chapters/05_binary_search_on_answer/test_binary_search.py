import random
from bisect import bisect_left


def test_examples(mine):
    assert mine.min_capacity([4, 2, 6, 3, 5], 3) == 8
    assert mine.min_capacity([7], 1) == 7


def test_one_day_and_one_group_per_day(mine):
    assert mine.min_capacity([4, 2, 6], 1) == 12
    assert mine.min_capacity([4, 2, 6], 3) == 6
    assert mine.min_capacity([4, 2, 6], 99) == 6


def test_matches_brute_force(mine, reference):
    rng = random.Random(5)
    for _ in range(500):
        groups = [rng.randint(1, 12) for _ in range(rng.randint(1, 10))]
        days = rng.randint(1, 10)
        assert mine.min_capacity(groups, days) == reference.brute_force(groups, days)


def test_drill_first_at_least(mine):
    rng = random.Random(55)
    for _ in range(300):
        values = sorted(rng.randint(0, 9) for _ in range(rng.randint(0, 9)))
        target = rng.randint(-1, 10)
        assert mine.first_at_least(values, target) == bisect_left(values, target)


def test_drill_min_review_speed(mine):
    assert mine.min_review_speed([3, 6, 7, 11], 8) == 4
    assert mine.min_review_speed([30, 11, 23, 4, 20], 5) == 30
