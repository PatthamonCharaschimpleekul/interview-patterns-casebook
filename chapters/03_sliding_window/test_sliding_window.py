import random


def test_examples(mine):
    assert mine.longest_distinct_run(["BKK", "HKT", "CNX", "HKT", "BKK"]) == 3
    assert mine.longest_distinct_run([]) == 0
    assert mine.longest_distinct_run(["BKK"] * 4) == 1


def test_left_never_moves_backwards(mine):
    assert mine.longest_distinct_run(list("abba")) == 2


def test_matches_brute_force(mine, reference):
    rng = random.Random(3)
    for _ in range(500):
        cities = [rng.choice("ABCDE") for _ in range(rng.randint(0, 12))]
        assert mine.longest_distinct_run(cities) == reference.brute_force(cities)


def test_drill_best_k_days(mine):
    assert mine.best_k_days([5, 1, 9, 2, 7], 2) == 11
    assert mine.best_k_days([-3, -1, -2], 1) == -1
    assert mine.best_k_days([1, 2], 3) is None


def test_drill_shortest_run_reaching(mine):
    rng = random.Random(33)
    for _ in range(300):
        bookings = [rng.randint(1, 9) for _ in range(rng.randint(0, 10))]
        target = rng.randint(1, 30)
        lengths = [
            j - i
            for i in range(len(bookings))
            for j in range(i + 1, len(bookings) + 1)
            if sum(bookings[i:j]) >= target
        ]
        assert mine.shortest_run_reaching(bookings, target) == min(lengths, default=None)
