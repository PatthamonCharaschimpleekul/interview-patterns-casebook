import random


def random_tree(module, rng, size):
    if size == 0:
        return None
    left = rng.randint(0, size - 1)
    return module.TreeNode(
        rng.randint(0, 9),
        random_tree(module, rng, left),
        random_tree(module, rng, size - 1 - left),
    )


def in_order(node):
    return in_order(node.left) + [node.value] + in_order(node.right) if node else []


def test_examples(mine):
    T = mine.TreeNode
    network = T("A", T("B", T("D", T("F")), T("E", None, T("G"))), T("C"))
    assert mine.longest_trip(network) == 4
    assert mine.longest_trip(None) == 0
    assert mine.longest_trip(T("A")) == 0


def test_longest_trip_may_avoid_the_root(mine):
    T = mine.TreeNode
    left = T("B", T("C", T("D", T("E"))), T("F", None, T("G", None, T("H"))))
    assert mine.longest_trip(T("A", left)) == 6


def test_matches_brute_force(mine, reference):
    rng = random.Random(14)
    for _ in range(300):
        root = random_tree(mine, rng, rng.randint(0, 12))
        assert mine.longest_trip(root) == reference.brute_force(root)


def test_drill_is_search_tree(mine):
    T = mine.TreeNode
    assert mine.is_search_tree(T(5, T(3), T(8)))
    assert not mine.is_search_tree(T(5, T(3, None, T(6)), T(8)))
    rng = random.Random(140)
    for _ in range(500):
        root = random_tree(mine, rng, rng.randint(0, 4))
        order = in_order(root)
        assert mine.is_search_tree(root) == all(a < b for a, b in zip(order, order[1:]))


def test_drill_levels(mine):
    T = mine.TreeNode
    assert mine.levels(T(1, T(2, T(4)), T(3))) == [[1], [2, 3], [4]]
    assert mine.levels(None) == []
