from collections import OrderedDict, defaultdict, deque


def brute_force(capacity, requests):
    recent = []
    hits = 0
    for page in requests:
        if page in recent:
            hits += 1
            recent.remove(page)
        elif len(recent) == capacity:
            recent.pop(0)
        recent.append(page)
    return hits


class Entry:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.older = None
        self.newer = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.entries = {}
        self.oldest = Entry()
        self.newest = Entry()
        self.oldest.newer = self.newest
        self.newest.older = self.oldest

    def _unlink(self, entry):
        entry.older.newer = entry.newer
        entry.newer.older = entry.older

    def _link_newest(self, entry):
        entry.older = self.newest.older
        entry.newer = self.newest
        entry.older.newer = entry
        self.newest.older = entry

    def get(self, key):
        entry = self.entries.get(key)
        if entry is None:
            return None
        self._unlink(entry)
        self._link_newest(entry)
        return entry.value

    def put(self, key, value):
        entry = self.entries.get(key)
        if entry is not None:
            self._unlink(entry)
            entry.value = value
        else:
            if len(self.entries) == self.capacity:
                stale = self.oldest.newer
                self._unlink(stale)
                del self.entries[stale.key]
            entry = Entry(key, value)
            self.entries[key] = entry
        self._link_newest(entry)


def count_hits(capacity, requests):
    cache = LRUCache(capacity)
    hits = 0
    for page in requests:
        if cache.get(page) is not None:
            hits += 1
        else:
            cache.put(page, True)
    return hits


class ShortLRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.entries = OrderedDict()

    def get(self, key):
        if key not in self.entries:
            return None
        self.entries.move_to_end(key)
        return self.entries[key]

    def put(self, key, value):
        self.entries[key] = value
        self.entries.move_to_end(key)
        if len(self.entries) > self.capacity:
            self.entries.popitem(last=False)


class RateLimiter:
    def __init__(self, limit, window):
        self.limit = limit
        self.window = window
        self.accepted = defaultdict(deque)

    def allow(self, user, now):
        times = self.accepted[user]
        while times and times[0] <= now - self.window:
            times.popleft()
        if len(times) == self.limit:
            return False
        times.append(now)
        return True
