import random


def test_examples(mine):
    routes = [(0, 1), (2, 3), (1, 0), (3, 4), (1, 2), (0, 4)]
    assert mine.routes_until_connected(5, routes) == 5
    assert mine.routes_until_connected(3, [(0, 1)]) == -1


def test_one_city_needs_no_route(mine):
    assert mine.routes_until_connected(1, []) == 0


def test_matches_brute_force(mine, reference):
    rng = random.Random(15)
    for _ in range(500):
        count = rng.randint(1, 7)
        routes = [(rng.randrange(count), rng.randrange(count)) for _ in range(rng.randint(0, 12))]
        assert mine.routes_until_connected(count, routes) == reference.brute_force(count, routes)


def test_drill_first_redundant(mine):
    assert mine.first_redundant(4, [(0, 1), (1, 2), (0, 2), (2, 3)]) == (0, 2)
    assert mine.first_redundant(3, [(0, 1), (1, 2)]) is None


def test_drill_merge_accounts(mine):
    accounts = [["a@x", "b@x"], ["c@x"], ["d@x", "b@x"], ["d@x", "e@x"]]
    assert mine.merge_accounts(accounts) == [["a@x", "b@x", "d@x", "e@x"], ["c@x"]]
    assert mine.merge_accounts([]) == []
