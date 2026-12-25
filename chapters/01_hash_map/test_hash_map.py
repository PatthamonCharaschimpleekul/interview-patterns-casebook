import random


def test_examples(mine):
    assert mine.first_pair([40, 25, 60, 35, 75], 100) == (0, 2)
    assert mine.first_pair([10, 20], 100) is None
    assert mine.first_pair([], 0) is None


def test_does_not_use_one_item_twice(mine):
    assert mine.first_pair([50, 10], 100) is None
    assert mine.first_pair([50, 50], 100) == (0, 1)


def test_duplicates_keep_the_earliest_index(mine):
    assert mine.first_pair([30, 30, 70], 100) == (0, 2)


def test_matches_brute_force(mine, reference):
    rng = random.Random(1)
    for _ in range(500):
        prices = [rng.randint(-5, 12) for _ in range(rng.randint(0, 9))]
        budget = rng.randint(-5, 20)
        assert mine.first_pair(prices, budget) == reference.brute_force(prices, budget)


def test_drill_count_pairs(mine):
    assert mine.count_pairs([50, 50, 50], 100) == 3
    assert mine.count_pairs([1, 2, 3, 4], 5) == 2


def test_drill_group_codes(mine):
    got = mine.group_codes(["bkk", "hkt", "kbk", "thk", "cnx"])
    assert got == [["bkk", "kbk"], ["hkt", "thk"], ["cnx"]]
