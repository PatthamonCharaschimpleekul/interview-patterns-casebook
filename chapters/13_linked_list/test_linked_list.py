import random


def build(module, values, loop_to=None):
    nodes = [module.Node(value) for value in values]
    for a, b in zip(nodes, nodes[1:]):
        a.next = b
    if loop_to is not None:
        nodes[-1].next = nodes[loop_to]
    return nodes


def values_of(head):
    out = []
    while head:
        out.append(head.value)
        head = head.next
    return out


def test_examples(mine):
    nodes = build(mine, "ABCDE", loop_to=2)
    assert mine.loop_start(nodes[0]) is nodes[2]
    assert mine.loop_start(build(mine, "ABC")[0]) is None
    assert mine.loop_start(None) is None


def test_page_that_redirects_to_itself(mine):
    nodes = build(mine, "A", loop_to=0)
    assert mine.loop_start(nodes[0]) is nodes[0]


def test_equal_values_are_not_the_same_node(mine):
    assert mine.loop_start(build(mine, "AAAA")[0]) is None


def test_every_small_shape(mine, reference):
    for size in range(1, 12):
        for loop_to in [None, *range(size)]:
            nodes = build(mine, range(size), loop_to)
            want = None if loop_to is None else nodes[loop_to]
            assert mine.loop_start(nodes[0]) is want
            assert reference.brute_force(nodes[0]) is want


def test_drill_reverse_list(mine):
    for size in range(1, 6):
        head = build(mine, range(size))[0]
        assert values_of(mine.reverse_list(head)) == list(range(size))[::-1]
    assert mine.reverse_list(None) is None


def test_drill_merge_sorted(mine):
    rng = random.Random(13)
    for _ in range(200):
        a = sorted(rng.randint(0, 9) for _ in range(rng.randint(0, 6)))
        b = sorted(rng.randint(0, 9) for _ in range(rng.randint(0, 6)))
        heads = [build(mine, values)[0] if values else None for values in (a, b)]
        assert values_of(mine.merge_sorted(*heads)) == sorted(a + b)
