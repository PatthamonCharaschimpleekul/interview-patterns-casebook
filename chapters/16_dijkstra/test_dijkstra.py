import random

FLIGHTS = [(0, 1, 90), (0, 2, 20), (2, 1, 30), (1, 3, 10), (2, 3, 80)]


def random_flights(rng, count):
    return [
        (rng.randrange(count), rng.randrange(count), rng.randint(0, 9))
        for _ in range(rng.randint(0, 12))
    ]


def test_examples(mine):
    assert mine.cheapest_fare(4, FLIGHTS, 0, 3) == 60
    assert mine.cheapest_fare(4, FLIGHTS, 3, 0) == -1


def test_already_there(mine):
    assert mine.cheapest_fare(2, [], 1, 1) == 0


def test_matches_brute_force(mine, reference):
    rng = random.Random(16)
    for _ in range(500):
        count = rng.randint(2, 6)
        flights = random_flights(rng, count)
        start, goal = rng.randrange(count), rng.randrange(count)
        want = reference.brute_force(count, flights, start, goal)
        assert mine.cheapest_fare(count, flights, start, goal) == want


def test_drill_cheapest_route(mine, reference):
    assert mine.cheapest_route(4, FLIGHTS, 0, 3) == [0, 2, 1, 3]
    rng = random.Random(160)
    for _ in range(300):
        count = rng.randint(2, 6)
        flights = random_flights(rng, count)
        start, goal = rng.randrange(count), rng.randrange(count)
        want = reference.brute_force(count, flights, start, goal)
        route = mine.cheapest_route(count, flights, start, goal)
        if want == -1:
            assert route == []
            continue
        assert (route[0], route[-1]) == (start, goal)
        legs = [
            min(p for a, b, p in flights if (a, b) == leg) for leg in zip(route, route[1:])
        ]
        assert sum(legs) == want


def test_drill_cheapest_with_limit(mine):
    assert mine.cheapest_with_limit(4, FLIGHTS, 0, 3, 3) == 60
    assert mine.cheapest_with_limit(4, FLIGHTS, 0, 3, 2) == 100
    assert mine.cheapest_with_limit(4, FLIGHTS, 0, 3, 1) == -1
    assert mine.cheapest_with_limit(4, FLIGHTS, 0, 0, 0) == 0
