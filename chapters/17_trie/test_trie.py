import random

CITIES = ["phuket", "phrae", "phitsanulok", "phayao", "pattaya", "bangkok"]


def random_names(rng):
    return ["".join(rng.choice("ab") for _ in range(rng.randint(1, 5))) for _ in range(rng.randint(0, 9))]


def test_examples(mine):
    assert mine.suggest(CITIES, ["p", "ph", "phr", "x"]) == [
        ["pattaya", "phayao", "phitsanulok"],
        ["phayao", "phitsanulok", "phrae"],
        ["phrae"],
        [],
    ]


def test_empty_prefix_and_full_name(mine):
    assert mine.suggest(["b", "a"], ["", "b", "bb"]) == [["a", "b"], ["b"], []]


def test_matches_brute_force(mine, reference):
    rng = random.Random(17)
    for _ in range(300):
        names, typed = random_names(rng), random_names(rng)
        assert mine.suggest(names, typed) == reference.brute_force(names, typed)


def test_drill_count_with_prefix(mine):
    rng = random.Random(170)
    for _ in range(300):
        names, typed = random_names(rng), random_names(rng) + [""]
        want = [sum(name.startswith(p) for name in names) for p in typed]
        assert mine.count_with_prefix(names, typed) == want


def test_drill_shortest_labels(mine):
    assert mine.shortest_labels(["phuket", "phrae", "krabi"]) == ["phu", "phr", "k"]
    assert mine.shortest_labels(["nan", "nangrong"]) == ["nan", "nang"]
