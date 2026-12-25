import random


class SlowCache:
    """A list of (key, value) pairs from oldest to newest: slow, obviously right."""

    def __init__(self, capacity):
        self.capacity = capacity
        self.pairs = []

    def get(self, key):
        for pair in self.pairs:
            if pair[0] == key:
                self.pairs.remove(pair)
                self.pairs.append(pair)
                return pair[1]
        return None

    def put(self, key, value):
        self.pairs = [pair for pair in self.pairs if pair[0] != key]
        self.pairs.append((key, value))
        self.pairs = self.pairs[-self.capacity:]


def check_against_slow_cache(cache_class):
    rng = random.Random(20)
    for _ in range(100):
        capacity = rng.randint(1, 4)
        cache, slow = cache_class(capacity), SlowCache(capacity)
        for step in range(40):
            key = rng.randint(0, 5)
            if rng.random() < 0.5:
                assert cache.get(key) == slow.get(key)
            else:
                cache.put(key, step)
                slow.put(key, step)


def test_examples(mine):
    cache = mine.LRUCache(2)
    cache.put("bkk", 1)
    cache.put("hkt", 2)
    assert cache.get("bkk") == 1
    cache.put("cnx", 3)
    assert cache.get("hkt") is None
    assert cache.get("bkk") == 1


def test_updating_does_not_evict(mine):
    cache = mine.LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 9)
    assert (cache.get("a"), cache.get("b")) == (9, 2)


def test_matches_slow_cache(mine):
    check_against_slow_cache(mine.LRUCache)


def test_count_hits(mine, reference):
    rng = random.Random(21)
    for _ in range(200):
        capacity = rng.randint(1, 4)
        requests = [rng.randint(0, 5) for _ in range(rng.randint(0, 20))]
        assert mine.count_hits(capacity, requests) == reference.brute_force(capacity, requests)


def test_drill_short_version(mine):
    check_against_slow_cache(mine.ShortLRUCache)


def test_drill_rate_limiter(mine):
    limiter = mine.RateLimiter(limit=2, window=10)
    assert [limiter.allow("ann", t) for t in (0, 1, 2, 9, 10, 11, 12)] == [
        True, True, False, False, True, True, False,
    ]
    assert limiter.allow("bo", 2)
