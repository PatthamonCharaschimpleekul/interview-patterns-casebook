import random


def test_examples(mine):
    assert mine.fewest_moves(["S.#.", "..#E", "...."]) == 6
    assert mine.fewest_moves(["S#E"]) == -1
    assert mine.fewest_moves([]) == -1


def test_neighbour_is_one_move(mine):
    assert mine.fewest_moves(["SE"]) == 1


def test_matches_brute_force(mine, reference):
    rng = random.Random(9)
    for _ in range(200):
        rows, cols = rng.randint(1, 4), rng.randint(2, 4)
        cells = [rng.choice("...#") for _ in range(rows * cols)]
        start, end = rng.sample(range(rows * cols), 2)
        cells[start], cells[end] = "S", "E"
        grid = ["".join(cells[r * cols:(r + 1) * cols]) for r in range(rows)]
        assert mine.fewest_moves(grid) == reference.brute_force(grid)


def test_drill_minutes_to_alert_all(mine):
    assert mine.minutes_to_alert_all(["Aoo", "oo.", ".oo"]) == 4
    assert mine.minutes_to_alert_all(["A.o"]) == -1
    assert mine.minutes_to_alert_all(["A"]) == 0
    assert mine.minutes_to_alert_all(["AoooA"]) == 2


def test_drill_count_islands(mine):
    assert mine.count_islands(["1100", "0100", "0011"]) == 2
    assert mine.count_islands([]) == 0
