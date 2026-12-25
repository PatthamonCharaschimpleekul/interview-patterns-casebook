import random
from itertools import product


def test_examples(mine):
    assert mine.fewest_vouchers([1, 30, 40], 60) == 2
    assert mine.fewest_vouchers([5, 10], 3) == -1
    assert mine.fewest_vouchers([5, 10], 0) == 0


def test_matches_brute_force(mine, reference):
    rng = random.Random(12)
    for _ in range(300):
        values = rng.sample(range(1, 9), rng.randint(1, 3))
        amount = rng.randint(0, 13)
        assert mine.fewest_vouchers(values, amount) == reference.brute_force(values, amount)


def test_drill_count_ways(mine):
    assert mine.count_ways([1, 2, 5], 5) == 4
    assert mine.count_ways([2], 3) == 0
    assert mine.count_ways([2], 0) == 1


def test_drill_best_non_adjacent(mine):
    rng = random.Random(120)
    for _ in range(300):
        revenue = [rng.randint(0, 9) for _ in range(rng.randint(0, 8))]
        want = 0
        for picks in product([0, 1], repeat=len(revenue)):
            if all(not (a and b) for a, b in zip(picks, picks[1:])):
                want = max(want, sum(r for r, p in zip(revenue, picks) if p))
        assert mine.best_non_adjacent(revenue) == want
