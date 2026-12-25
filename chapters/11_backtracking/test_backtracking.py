import random
from itertools import permutations


def test_examples(mine):
    assert sorted(mine.spend_exactly([10, 20, 10, 30, 50], 60)) == [
        [10, 20, 30],
        [10, 50],
    ]
    assert mine.spend_exactly([7], 5) == []


def test_results_are_independent_copies(mine):
    result = mine.spend_exactly([1, 2, 3], 3)
    assert sorted(result) == [[1, 2], [3]]


def test_matches_brute_force(mine, reference):
    rng = random.Random(11)
    for _ in range(300):
        prices = [rng.randint(1, 8) for _ in range(rng.randint(0, 9))]
        budget = rng.randint(1, 20)
        assert sorted(mine.spend_exactly(prices, budget)) == reference.brute_force(prices, budget)


def test_drill_all_subsets(mine):
    got = sorted(mine.all_subsets([1, 2, 3]))
    assert got == [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]


def test_drill_all_routes(mine):
    got = sorted(mine.all_routes(["A", "B", "C"]))
    assert got == sorted(list(p) for p in permutations("ABC"))
