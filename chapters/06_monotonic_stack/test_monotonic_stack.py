import random


def test_examples(mine):
    assert mine.days_until_higher([70, 60, 65, 50, 80]) == [4, 1, 2, 1, 0]
    assert mine.days_until_higher([]) == []


def test_equal_is_not_higher(mine):
    assert mine.days_until_higher([50, 50, 60]) == [2, 1, 0]


def test_matches_brute_force(mine, reference):
    rng = random.Random(6)
    for _ in range(500):
        prices = [rng.randint(1, 8) for _ in range(rng.randint(0, 12))]
        assert mine.days_until_higher(prices) == reference.brute_force(prices)


def test_drill_brackets_match(mine):
    assert mine.brackets_match("a(b[c]{d})")
    assert not mine.brackets_match("(]")
    assert not mine.brackets_match("(")
    assert not mine.brackets_match(")")


def test_drill_largest_rectangle(mine):
    rng = random.Random(66)
    for _ in range(300):
        heights = [rng.randint(0, 7) for _ in range(rng.randint(0, 9))]
        want = max(
            (
                min(heights[i:j]) * (j - i)
                for i in range(len(heights))
                for j in range(i + 1, len(heights) + 1)
            ),
            default=0,
        )
        assert mine.largest_rectangle(heights) == want
