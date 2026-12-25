import random


def test_examples(mine):
    assert mine.best_pair_total([10, 25, 40, 55, 80], 90) == 90
    assert mine.best_pair_total([10, 25, 40, 55, 80], 70) == 65
    assert mine.best_pair_total([60, 70], 100) is None


def test_too_few_items(mine):
    assert mine.best_pair_total([], 10) is None
    assert mine.best_pair_total([5], 10) is None


def test_matches_brute_force(mine, reference):
    rng = random.Random(2)
    for _ in range(500):
        prices = sorted(rng.randint(-10, 20) for _ in range(rng.randint(0, 10)))
        budget = rng.randint(-15, 35)
        assert mine.best_pair_total(prices, budget) == reference.brute_force(prices, budget)


def test_drill_count_affordable_pairs(mine):
    rng = random.Random(22)
    for _ in range(300):
        prices = sorted(rng.randint(0, 15) for _ in range(rng.randint(0, 9)))
        budget = rng.randint(0, 30)
        want = sum(
            prices[i] + prices[j] <= budget
            for i in range(len(prices))
            for j in range(i + 1, len(prices))
        )
        assert mine.count_affordable_pairs(prices, budget) == want


def test_drill_dedupe_sorted(mine):
    values = [1, 1, 2, 3, 3, 3]
    length = mine.dedupe_sorted(values)
    assert length == 3
    assert values[:length] == [1, 2, 3]
    assert mine.dedupe_sorted([]) == 0
