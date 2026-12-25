"""Your attempt. Check it with: pytest --mine chapters/20_lru_cache"""


class Entry:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.older = None
        self.newer = None


class LRUCache:
    def __init__(self, capacity):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError


def count_hits(capacity, requests):
    """How many requests were already in an LRU cache of this capacity."""
    raise NotImplementedError


class ShortLRUCache:
    def __init__(self, capacity):
        raise NotImplementedError

    def get(self, key):
        raise NotImplementedError

    def put(self, key, value):
        raise NotImplementedError


class RateLimiter:
    def __init__(self, limit, window):
        raise NotImplementedError

    def allow(self, user, now):
        raise NotImplementedError
