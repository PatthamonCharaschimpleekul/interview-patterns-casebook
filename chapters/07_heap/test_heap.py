import random


def test_examples(mine):
    assert mine.rooms_needed([(1, 4), (2, 6), (4, 7), (5, 8)]) == 3
    assert mine.rooms_needed([]) == 0


def test_checkout_day_frees_the_room(mine):
    assert mine.rooms_needed([(1, 3), (3, 5)]) == 1


def test_input_is_not_modified(mine):
    bookings = [(5, 6), (1, 2)]
    mine.rooms_needed(bookings)
    assert bookings == [(5, 6), (1, 2)]


def test_matches_brute_force(mine, reference):
    rng = random.Random(7)
    for _ in range(500):
        bookings = []
        for _ in range(rng.randint(0, 10)):
            start = rng.randint(0, 12)
            bookings.append((start, start + rng.randint(1, 6)))
        assert mine.rooms_needed(bookings) == reference.brute_force(bookings)


def test_drill_top_k(mine):
    assert mine.top_k([7, 9, 3, 9, 5], 3) == [9, 9, 7]
    assert mine.top_k([1], 5) == [1]
    assert mine.top_k([1], 0) == []


def test_drill_merge_feeds(mine):
    assert mine.merge_feeds([[1, 4, 9], [], [2, 4], [3]]) == [1, 2, 3, 4, 4, 9]
