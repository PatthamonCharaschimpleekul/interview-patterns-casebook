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
}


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
        for n in sizes:
            args = build(n)
            print(f"| {n:,} | {show(seconds(module.brute_force, args))} | {show(seconds(fast, args))} |")
        print(f"| {big:,} | not run | {show(seconds(fast, build(big)))} |")


if __name__ == "__main__":
    main(sys.argv[1:])
