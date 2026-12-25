import random


def test_examples(mine):
    assert mine.merge_closures([(8, 10), (1, 3), (2, 6), (6, 7)]) == [(1, 7), (8, 10)]
    assert mine.merge_closures([]) == []


def test_contained_interval_does_not_shrink_the_outer_one(mine):
    assert mine.merge_closures([(1, 10), (2, 3)]) == [(1, 10)]


def test_matches_brute_force(mine, reference):
    rng = random.Random(8)
    for _ in range(500):
        closures = []
        for _ in range(rng.randint(0, 8)):
            start = rng.randint(0, 20)
            closures.append((start, start + rng.randint(1, 6)))
        assert mine.merge_closures(closures) == reference.brute_force(closures)


def test_drill_most_bookings(mine):
    rng = random.Random(88)
    for _ in range(200):
        requests = []
        for _ in range(rng.randint(0, 7)):
            start = rng.randint(0, 10)
            requests.append((start, start + rng.randint(1, 5)))
        want = 0
        for mask in range(1 << len(requests)):
            chosen = sorted(r for i, r in enumerate(requests) if mask >> i & 1)
            if all(a[1] <= b[0] for a, b in zip(chosen, chosen[1:])):
                want = max(want, len(chosen))
        assert mine.most_bookings(requests) == want


def test_drill_open_gaps(mine):
    rng = random.Random(888)
    assert mine.open_gaps([(3, 5), (4, 8)], 0, 10) == [(0, 3), (8, 10)]
    for _ in range(300):
        closures = []
        for _ in range(rng.randint(0, 5)):
            start = rng.randint(-3, 14)
            closures.append((start, start + rng.randint(1, 5)))
        gaps = mine.open_gaps(closures, 0, 12)
        open_days = {d for start, end in gaps for d in range(start, end)}
        want = {d for d in range(12) if not any(s <= d < e for s, e in closures)}
        assert open_days == want
        assert all(start < end for start, end in gaps)
