"""Time each chapter's brute force against its pattern: python tools/bench.py"""
import importlib.util
import random
import sys
import time
from pathlib import Path

CHAPTERS = Path(__file__).resolve().parent.parent / "chapters"


def rising(n):
    return list(range(1, n + 1))


def booking_list(n):
    rng = random.Random(0)
    starts = [rng.randrange(n) for _ in range(n)]
    return [(s, s + rng.randint(1, 9)) for s in starts]


def far_apart(n):
    return [(10 * i, 10 * i + 5) for i in range(n)]


def open_grid(n):
    rows = [["."] * n for _ in range(n)]
    rows[0][0], rows[-1][-1] = "S", "E"
    return ["".join(row) for row in rows]


def reversed_chain(n):
    return n, [(i + 1, i) for i in range(n - 1)]


def redirect_chain(module, n):
    head = None
    for value in range(n):
        head = module.Node(value, head)
    return (head,)


def rail_tree(module, n):
    """A single line for small n (worst case), a balanced tree for the big run."""
    if n <= 800:
        root = None
        for value in range(n):
            root = module.TreeNode(value, root)
        return (root,)
    nodes = [module.TreeNode(value) for value in range(n)]
    for i, node in enumerate(nodes):
        node.left = nodes[2 * i + 1] if 2 * i + 1 < n else None
        node.right = nodes[2 * i + 2] if 2 * i + 2 < n else None
    return (nodes[0],)


def flight_map(n):
    """Every pair of cities for small n, five random flights per city for the big run."""
    rng = random.Random(0)
    if n <= 100:
        pairs = [(a, b) for a in range(n) for b in range(n) if a != b]
    else:
        pairs = [(rng.randrange(n), rng.randrange(n)) for _ in range(5 * n)]
    return n, [(a, b, rng.randint(1, 99)) for a, b in pairs], 0, n - 1


def hotel_names(n):
    rng = random.Random(0)
    names = ["".join(rng.choices("abcdefghij", k=8)) for _ in range(n)]
    return names, [name[:3] for name in names]


def hotel_db(module, n):
    rng = random.Random(0)
    hotels = [(i, f"Hotel {i}", "X") for i in range(n)]
    bookings = [(rng.randrange(n), "guest", 100, "confirmed") for _ in range(10 * n)]
    return (module.make_db(hotels, bookings),)


# chapter -> (fast function, brute sizes, extra size only the pattern runs, input builder)
CASES = {
    "01_hash_map": ("first_pair", [1000, 4000], 100_000, lambda n: (rising(n), 0)),
    "02_two_pointers": ("best_pair_total", [1000, 4000], 100_000, lambda n: (rising(n), n)),
    "03_sliding_window": ("longest_distinct_run", [100, 400], 100_000, lambda n: (rising(n),)),
    "04_prefix_sums": ("count_periods", [1000, 4000], 100_000, lambda n: ([1, -1] * (n // 2), 0)),
    "05_binary_search_on_answer": ("min_capacity", [100, 400], 100_000, lambda n: ([100] * n, 2)),
    "06_monotonic_stack": ("days_until_higher", [1000, 4000], 100_000, lambda n: (rising(n)[::-1],)),
    "07_heap": ("rooms_needed", [1000, 4000], 100_000, lambda n: (booking_list(n),)),
    "08_intervals": ("merge_closures", [1000, 4000], 100_000, lambda n: (far_apart(n),)),
    "09_bfs": ("fewest_moves", [4, 5], 300, lambda n: (open_grid(n),)),
    "10_topological_sort": ("task_order", [8, 10], 100_000, reversed_chain),
    "11_backtracking": ("spend_exactly", [16, 20], 40, lambda n: (rising(n), 20)),
    "12_dynamic_programming": ("fewest_vouchers", [20, 28], 100_000, lambda n: ([1, 2, 5], n)),
    "13_linked_list": ("loop_start", [1000, 4000], 100_000, redirect_chain),
    "14_binary_tree": ("longest_trip", [200, 800], 100_000, rail_tree),
    "15_union_find": ("routes_until_connected", [500, 2000], 100_000, lambda n: (n, [(i, i + 1) for i in range(n - 1)])),
    "16_dijkstra": ("cheapest_fare", [7, 9], 100_000, flight_map),
    "17_trie": ("suggest", [1000, 4000], 100_000, hotel_names),
    "18_grid_dp": ("edit_distance", [7, 9], 1000, lambda n: ("a" * n, "b" * n)),
    "19_sql": ("revenue_by_hotel", [200, 800], 20_000, hotel_db),
    "20_lru_cache": ("count_hits", [1000, 4000], 100_000, lambda n: (n, rising(n) * 2)),
}

# These builders need classes or helpers from the chapter itself.
NEED_MODULE = {redirect_chain, rail_tree, hotel_db}


def load(chapter):
    path = CHAPTERS / chapter / "solution.py"
    spec = importlib.util.spec_from_file_location(chapter, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def seconds(function, args):
    start = time.perf_counter()
    function(*args)
    return time.perf_counter() - start


def show(value):
    return f"{value * 1000:,.2f} ms" if value < 1 else f"{value:,.2f} s"


def main(wanted):
    for chapter, (name, sizes, big, build) in CASES.items():
        if wanted and not any(chapter.startswith(w) for w in wanted):
            continue
        module = load(chapter)
        fast = getattr(module, name)
        print(f"\n{chapter}")
        print("| n | brute force | pattern |")
        print("|---:|---:|---:|")

        def make(n):
            return build(module, n) if build in NEED_MODULE else build(n)

        for n in sizes:
            args = make(n)
            print(f"| {n:,} | {show(seconds(module.brute_force, args))} | {show(seconds(fast, args))} |")
        print(f"| {big:,} | not run | {show(seconds(fast, make(big)))} |")


if __name__ == "__main__":
    main(sys.argv[1:])
