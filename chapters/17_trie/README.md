# 17 · Trie: share the beginnings

## The case

You are building the search box of a travel site. After each letter, it shows up to **three** hotel or city names that start with what the user has typed, in alphabetical order. Given all names and a list of typed prefixes, return the suggestions for each.

```
names = [phuket, phrae, phitsanulok, phayao, pattaya, bangkok]

"p"    ->  pattaya, phayao, phitsanulok
"phr"  ->  phrae
"x"    ->  nothing
```

## Start with the obvious solution

```python
def brute_force(names, typed):
    answers = []
    for prefix in typed:
        matches = [name for name in names if name.startswith(prefix)]
        answers.append(sorted(matches)[:3])
    return answers
```

Every keystroke looks at every name. With a million names and thousands of users typing, the same comparisons are repeated all day.

## The insight

`phuket`, `phrae`, `phitsanulok` and `phayao` all begin with `ph`. Store that beginning **once**.

A **trie** is a tree in which each step down adds a letter. Each node stands for a prefix, namely the letters on the way to it:

```
(root)
 ├─ p
 │  ├─ a ─ t ─ t ...        pattaya
 │  └─ h
 │     ├─ a ─ y ...         phayao
 │     ├─ i ─ t ...         phitsanulok
 │     ├─ r ─ a ─ e         phrae
 │     └─ u ─ k ...         phuket
 └─ b ─ a ─ n ...           bangkok
```

Looking up `ph` takes two steps, whether there are six names or six million.

Then a second idea: **store the answer in the node.** If we insert the names in sorted order, the first three to pass through a node are exactly its three alphabetically smallest. Nothing has to be collected when the user types.

This is a common engineering trade: do more work once, when building, to do almost none for each request.

## Watch it run

What some of the nodes hold after inserting all names in sorted order:

| node | names passing through | stored suggestions |
|---|---|---|
| (root) | 6 | bangkok, pattaya, phayao |
| `p` | 5 | pattaya, phayao, phitsanulok |
| `ph` | 4 | phayao, phitsanulok, phrae |
| `phr` | 1 | phrae |

`phuket` passed through `ph` as well, but the node already held three names. Because names arrive in sorted order, anything turned away comes later in the alphabet.

## The code

```python
def suggest(names, typed):
    root = {"next": {}, "top": []}
    for name in sorted(names):
        node = root
        if len(node["top"]) < 3:
            node["top"].append(name)
        for letter in name:
            node = node["next"].setdefault(letter, {"next": {}, "top": []})
            if len(node["top"]) < 3:
                node["top"].append(name)
    answers = []
    for prefix in typed:
        node = root
        for letter in prefix:
            node = node["next"].get(letter)
            if node is None:
                break
        answers.append(list(node["top"]) if node else [])
    return answers
```

`setdefault` returns the existing child, or creates it if it is missing, all in one call.

`list(node["top"])` returns a copy. Handing out the node's own list would let a caller change the index by accident.

## Why it is correct

A name passes through the node of prefix `p` exactly when it starts with `p`. Names arrive in alphabetical order, so the first three to pass through are the three smallest among them. If a letter has no child, no name has that prefix, and the answer is empty.

## Cost

With total name length `T`, `n` names, and a typed prefix of length `L`:

| | Build | Each lookup |
|---|---|---|
| Brute force | nothing | O(n) prefix checks, plus sorting the matches |
| Trie | O(T), after sorting the names | O(L) |

The timing includes building the trie. Here `n` is both the number of names and the number of lookups:

| n | brute force | pattern |
|---:|---:|---:|
| 1,000 | 18.24 ms | 2.77 ms |
| 4,000 | 289.54 ms | 20.99 ms |
| 100,000 | not run | 856.22 ms |

The gap is smaller than in earlier chapters, because building the trie is real work. It pays off when there are many lookups.

### The simpler alternative

Sort the names once. All names with the same prefix now sit next to each other, and [binary search](../05_binary_search_on_answer) finds the first in O(L · log n). For a fixed list this is less code and far less memory, since each trie node here costs a dictionary and a list. **Mention it.** Choosing a trie knowingly is much stronger than reaching for it by reflex. Tries win when names are added all the time, or when you walk letter by letter anyway.

## Traps

1. **Prefix or whole word?** Reaching a node proves that some name *starts* that way, not that it *is* a name. If you need whole words, mark the ends.
2. **Letters that were never inserted.** Use `.get(letter)` and handle `None`. Creating nodes during a lookup makes the trie grow with every typo.
3. **Upper and lower case, accents, spaces.** Real search boxes normalise first. Ask what to assume.
4. **Memory.** A Python dictionary per letter is heavy. Say so if the data is large.

## How to recognise it

*Prefix*, *autocomplete*, *starts with*, *dictionary of words* combined with letter-by-letter movement (word search in a grid), *longest matching prefix* (how routers pick a route).

## Say it in the interview

> "Scanning all names per keystroke repeats work. I'll build a trie and store the first three names in each node, inserting in sorted order so they're the smallest. A lookup then costs only the length of the prefix. For a fixed list, a sorted array with binary search would use less memory. I'd pick the trie if names change often."

## Drills

Run `pytest --mine chapters/17_trie`.

**Drill A, `count_with_prefix(names, typed)`:** how many names start with each prefix? The empty prefix matches all names.

<details><summary>Hint</summary>

What could each node keep instead of three names?
</details>

<details><summary>Solution</summary>

The same structure with a different summary. Whatever you can update as a name passes by can be stored in the node.

```python
def count_with_prefix(names, typed):
    root = {"next": {}, "count": 0}
    for name in names:
        node = root
        node["count"] += 1
        for letter in name:
            node = node["next"].setdefault(letter, {"next": {}, "count": 0})
            node["count"] += 1
    counts = []
    for prefix in typed:
        node = root
        for letter in prefix:
            node = node["next"].get(letter)
            if node is None:
                break
        counts.append(node["count"] if node else 0)
    return counts
```
</details>

**Drill B, `shortest_labels(names)`:** the names are distinct. For each, find the shortest prefix that no other name shares, for example for keyboard shortcuts. If there is none, use the whole name.

<details><summary>Hint</summary>

Walk down along the name. At which node are you alone?
</details>

<details><summary>Solution</summary>

A count of 1 means only this name came through. `nan` and `nangrong` show the exception: `nan` is never alone, so it keeps its full name.

```python
def shortest_labels(names):
    root = {"next": {}, "count": 0}
    for name in names:
        node = root
        for letter in name:
            node = node["next"].setdefault(letter, {"next": {}, "count": 0})
            node["count"] += 1
    labels = []
    for name in names:
        node = root
        label = name
        for i, letter in enumerate(name):
            node = node["next"][letter]
            if node["count"] == 1:
                label = name[:i + 1]
                break
        labels.append(label)
    return labels
```
</details>

---

[Contents](../../README.md) · Next: [18_grid_dp](../18_grid_dp)
