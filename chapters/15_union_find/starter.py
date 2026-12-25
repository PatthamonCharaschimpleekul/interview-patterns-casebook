"""Your attempt. Check it with: pytest --mine chapters/15_union_find"""


def find(parent, item):
    """The leader of the group that item belongs to."""
    raise NotImplementedError


def union(parent, size, a, b):
    """Merge two groups. Return False if they were already one group."""
    raise NotImplementedError


def routes_until_connected(count, routes):
    """How many routes until every city is connected, or -1."""
    raise NotImplementedError


def first_redundant(count, routes):
    """The first route between two cities that were already connected, or None."""
    raise NotImplementedError


def merge_accounts(accounts):
    """Merge accounts that share an address. Return sorted lists of addresses, sorted."""
    raise NotImplementedError
