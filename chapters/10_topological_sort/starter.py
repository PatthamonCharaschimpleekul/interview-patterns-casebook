"""Your attempt. Check it with: pytest --mine chapters/10_topological_sort"""


def task_order(count, rules):
    """Any order that respects every (before, after) rule, or [] for a cycle."""
    raise NotImplementedError


def smallest_order(count, rules):
    """The lexicographically smallest valid order, or [] for a cycle."""
    raise NotImplementedError


def earliest_finish(durations, rules):
    """Finish time when tasks may run in parallel, or -1 for a cycle."""
    raise NotImplementedError
