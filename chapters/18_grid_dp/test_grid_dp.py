import random
from itertools import combinations


def word(rng, longest):
    return "".join(rng.choice("abc") for _ in range(rng.randint(0, longest)))


def test_examples(mine):
    assert mine.edit_distance("bankok", "bangkok") == 1
    assert mine.edit_distance("pukhet", "phuket") == 2
    assert mine.edit_distance("krabi", "krabi") == 0


def test_empty_text(mine):
    assert mine.edit_distance("", "nan") == 3
    assert mine.edit_distance("nan", "") == 3
    assert mine.edit_distance("", "") == 0


def test_matches_brute_force(mine, reference):
    rng = random.Random(18)
    for _ in range(300):
        a, b = word(rng, 6), word(rng, 6)
        assert mine.edit_distance(a, b) == reference.brute_force(a, b)


def test_drill_longest_common(mine):
    assert mine.longest_common("bangkok", "bako") == 4
    rng = random.Random(180)
    for _ in range(200):
        a, b = word(rng, 6), word(rng, 6)
        shared = {
            "".join(c) for n in range(len(a) + 1) for c in combinations(a, n)
        } & {"".join(c) for n in range(len(b) + 1) for c in combinations(b, n)}
        assert mine.longest_common(a, b) == max(map(len, shared))


def test_drill_best_packing(mine):
    rng = random.Random(181)
    for _ in range(200):
        n = rng.randint(0, 6)
        weights = [rng.randint(1, 8) for _ in range(n)]
        values = [rng.randint(0, 9) for _ in range(n)]
        limit = rng.randint(0, 18)
        want = max(
            sum(values[i] for i in picked)
            for k in range(n + 1)
            for picked in combinations(range(n), k)
            if sum(weights[i] for i in picked) <= limit
        )
        assert mine.best_packing(weights, values, limit) == want
