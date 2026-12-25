# 20 · LRU cache: combine two structures

## The case

Loading a hotel page takes a second, so a server keeps recently used pages in memory. There is room for only `capacity` of them. When it is full and a new page arrives, the page that has **gone unused for longest** must leave. This rule is called *least recently used*, LRU.

Build it so that both operations take **constant time**:

- `get(key)`: return the value, or `None`. This counts as a use.
- `put(key, value)`: store or replace. This also counts as a use. If a new key does not fit, evict the least recently used one.

```
capacity = 2
put(bkk)  put(hkt)  get(bkk)  put(cnx)      evicts hkt, because bkk was used more recently
```

This is a *design* question. You are judged on your choice of data structures more than on clever logic.

## Start with the obvious solution

Keep the pages in a list, oldest first. This version just counts how many requests were already in the cache (the *hits*):

```python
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
```

`page in recent`, `remove` and `pop(0)` all walk through or shift the list, so each request is O(capacity).

## The insight

Write down what is needed and what each structure can do:

| Need | Dictionary | List | Doubly linked list |
|---|---|---|---|
| Find a key | **O(1)** | O(n) | O(n) |
| Move an item to the end | no order of use | O(n) | **O(1)**, if you are holding the node |
| Remove the oldest | no order of use | O(n) at the front | **O(1)** |

No column is all green. But look at the condition in the last one: *if you are holding the node*. The dictionary can hand it to you.

So use both. **The dictionary finds the node, and the linked list keeps the order.** They store the same entries, and each covers the weakness of the other.

```python
class Entry:
    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.older = None
        self.newer = None
```

Unlike the list in [chapter 13](../13_linked_list), each entry knows **both** neighbours. That is what allows it to be cut out without walking to it.

Two dummy entries stand at the ends. Every real entry then always has a neighbour on each side, so there is no special case for an empty list, the first entry or the last.

```
[oldest] <-> hkt <-> bkk <-> [newest]
  dummy       ^                dummy
              next to be evicted
```

## Watch it run

Capacity 2, order shown from oldest to newest:

| operation | what happens | order afterwards |
|---|---|---|
| `put(bkk)` | added | bkk |
| `put(hkt)` | added | bkk, hkt |
| `get(bkk)` | found, becomes the newest | hkt, bkk |
| `put(cnx)` | full: evict `hkt`, then add | bkk, cnx |
| `get(hkt)` | `None`, it was evicted | bkk, cnx |

## The code

```python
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
```

All pointer changes live in two small helpers. "Mark as used" is simply *unlink, then link at the newest end*. If you write only those two correctly, the rest reads like the specification.

**Why does an entry store its own key?** When evicting, we start from the list and must delete the entry from the dictionary. Without the key we would have to search for it. Interviewers like to ask about this.

Counting hits then takes a few lines:

```python
def count_hits(capacity, requests):
    cache = LRUCache(capacity)
    hits = 0
    for page in requests:
        if cache.get(page) is not None:
            hits += 1
        else:
            cache.put(page, True)
    return hits
```

## Why it is correct

Three statements hold after every operation:

1. The dictionary and the list contain exactly the same entries.
2. The list runs from least to most recently used.
3. There are at most `capacity` entries.

Check each branch of `put` and `get` against them. Every use moves the entry to the newest end, which keeps (2). Every eviction removes from both structures, which keeps (1), and it happens before an insertion that would break (3).

For design questions, stating such invariants is the equivalent of a proof.

## Cost

| | Each operation | Memory |
|---|---|---|
| List | O(capacity) | O(capacity) |
| Dictionary + linked list | O(1) on average | O(capacity) |

`n` is the capacity. The program requests `n` pages, then the same ones again:

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 2.23 ms | 0.37 ms |
| 4,000 | 34.16 ms | 1.78 ms |
| 100,000 | not run | 49.45 ms |

## Traps

1. **Evicting when an existing key is updated.** The size does not grow. Check for the key first.
2. **Forgetting that `get` is a use.** Then you have built "oldest inserted leaves first", a different rule.
3. **Deleting from one structure only.** The dictionary keeps growing, and the cache returns pages that were evicted.
4. **`None` as a stored value.** Here `get` cannot distinguish "missing" from "stored `None`". Ask whether that matters.
5. **Several threads.** Even `get` changes the order, so shared use needs a lock. A good point to mention.

## How to recognise it

*Design a structure that supports ... in O(1)*. Method: list the operations, write down which structure makes each one fast, and combine two when none does everything. Other combinations of this kind are dictionary + list (random element in O(1)) and dictionary + heap (priorities that can change).

## Say it in the interview

> "I need fast lookup and fast reordering. A dictionary gives the lookup. A doubly linked list gives constant-time removal if I already have the node, and the dictionary gives me the node. Used entries move to the newest end, and I evict from the other end. Each entry stores its key so I can delete it from the dictionary. Python's OrderedDict does the same, if I may use it."

## Drills

Run `pytest --mine chapters/20_lru_cache`.

**Drill A, `ShortLRUCache`:** the same behaviour with `collections.OrderedDict`.

<details><summary>Hint</summary>

Look up `move_to_end` and `popitem(last=False)`.
</details>

<details><summary>Solution</summary>

This is what you would write at work. In an interview, ask first whether it is allowed, and be ready to explain what it does inside: a dictionary plus a doubly linked list.

```python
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
```
</details>

**Drill B, `RateLimiter(limit, window)`:** `allow(user, now)` returns `True` if the user has had fewer than `limit` accepted requests in the last `window` seconds, and counts the request if it is accepted. An accepted request at time `t` stops counting at `t + window`. Times never decrease.

<details><summary>Hint</summary>

Which old requests matter, and at which end of the queue are they? Compare with the [sliding window](../03_sliding_window).
</details>

<details><summary>Solution</summary>

One queue of times per user. Expired times leave at the front, new ones join at the back. Each time enters and leaves once, so an operation is O(1) on average over many calls. Refused requests are not recorded, so someone who keeps trying is not locked out forever.

```python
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
```
</details>

---

[Contents](../../README.md)
