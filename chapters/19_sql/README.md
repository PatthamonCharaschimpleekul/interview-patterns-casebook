# 19 · SQL: ask one good question

## The case

A dashboard shows **every** hotel with its confirmed revenue, highest first, and by name when equal. Hotels without confirmed bookings must appear with `0`.

| hotels | | | | bookings | | | |
|---|---|---|---|---|---|---|---|
| **id** | **name** | **city** | | **hotel_id** | **guest** | **price** | **status** |
| 1 | Lotus | Bangkok | | 1 | Ann | 100 | confirmed |
| 2 | Mango | Bangkok | | 1 | Bo | 50 | cancelled |
| 3 | Pearl | Phuket | | 2 | Ann | 70 | confirmed |
| | | | | 2 | Cy | 60 | confirmed |
| | | | | 3 | Bo | 90 | cancelled |

Expected: `Mango 130`, `Lotus 100`, `Pearl 0`.

Tests for full-stack roles often include SQL. The chapter uses SQLite, which comes with Python, so there is nothing to install:

```python
def make_db(hotels, bookings):
    db = sqlite3.connect(":memory:")
    db.executescript("""
        CREATE TABLE hotels (id INTEGER PRIMARY KEY, name TEXT, city TEXT);
        CREATE TABLE bookings (
            id INTEGER PRIMARY KEY,
            hotel_id INTEGER REFERENCES hotels(id),
            guest TEXT,
            price INTEGER,
            status TEXT
        );
    """)
    db.executemany("INSERT INTO hotels VALUES (?, ?, ?)", hotels)
    db.executemany(
        "INSERT INTO bookings (hotel_id, guest, price, status) VALUES (?, ?, ?, ?)",
        bookings,
    )
    return db
```

## Start with the obvious solution

Fetch the hotels, then ask for each one's bookings.

```python
def brute_force(db):
    report = []
    for hotel_id, name in db.execute("SELECT id, name FROM hotels").fetchall():
        total = 0
        rows = db.execute(
            "SELECT price, status FROM bookings WHERE hotel_id = ?", (hotel_id,)
        )
        for price, status in rows:
            if status == "confirmed":
                total += price
        report.append((name, total))
    return sorted(report, key=lambda row: (-row[1], row[0]))
```

This is the famous **N+1 query problem**: one query for the list and one more for each of the N rows. It is easy to write by accident when an ORM loads related objects inside a loop. In production each query also travels over the network, so 1,000 hotels at 2 ms each means 2 seconds before anything is shown.

## The insight

Describe the **result** and let the database plan the work. Build the query in the order in which SQL evaluates it, which is not the order in which you write it:

| Step | Clause | Question it answers |
|---|---|---|
| 1 | `FROM` / `JOIN` | Which rows belong together? |
| 2 | `WHERE` | Which **rows** do I keep? |
| 3 | `GROUP BY` | What does one output line stand for? |
| 4 | `HAVING` | Which **groups** do I keep? |
| 5 | `SELECT` | What do I show? |
| 6 | `ORDER BY`, `LIMIT` | In what order, and how many? |

This table explains many error messages. In standard SQL, for example, `WHERE` cannot use an alias or a `SUM` from `SELECT`, because neither exists yet at step 2.

## Watch it run

The word "every" is the hard part. An ordinary `JOIN` keeps only hotels *with* a match. A `LEFT JOIN` keeps all hotels and fills in `NULL` where there is no booking.

But then where does `status = 'confirmed'` go? The two versions look almost the same:

| `... ON b.hotel_id = h.id AND b.status = 'confirmed'` | `... ON b.hotel_id = h.id WHERE b.status = 'confirmed'` |
|---|---|
| Lotus, 100<br>Mango, 70<br>Mango, 60<br>Pearl, NULL | Lotus, 100<br>Mango, 70<br>Mango, 60 |
| Pearl is kept | **Pearl is gone** |

In the second version the join does keep Pearl at first, with its cancelled booking. Then `WHERE` throws that row away, and the hotel disappears from the dashboard. **A condition on the right-hand table of a `LEFT JOIN` belongs in `ON`.** The mistake is easy to miss, because the query runs without an error and most of the numbers are right.

## The code

```python
def revenue_by_hotel(db):
    return db.execute("""
        SELECT h.name, COALESCE(SUM(b.price), 0) AS revenue
        FROM hotels AS h
        LEFT JOIN bookings AS b
            ON b.hotel_id = h.id AND b.status = 'confirmed'
        GROUP BY h.id, h.name
        ORDER BY revenue DESC, h.name
    """).fetchall()
```

- **`COALESCE(SUM(...), 0)`**: the sum of nothing is `NULL`, not 0. `COALESCE` returns its first value that is not `NULL`.
- **`GROUP BY h.id, h.name`**: grouping by name alone would merge two hotels that are both called Lotus. Group by the key.
- **`ORDER BY revenue DESC, h.name`**: the second key makes ties predictable. Without it, the order of equal rows is not guaranteed.

## `WHERE` or `HAVING`?

`WHERE` filters rows **before** grouping, `HAVING` filters groups **after**. "Confirmed bookings only" is a property of a row. "At least two bookings" is a property of a group.

## Cost

| | Queries | Work without an index |
|---|---|---|
| N+1 | N + 1 | every query scans all bookings |
| One join | 1 | depends on the plan the database chooses |

Here `n` is the number of hotels, with ten bookings each, in memory and without network delay. Real N+1 problems look worse:

| n | brute force | pattern |
|---:|---:|---:|
| 200 | 10.20 ms | 1.05 ms |
| 800 | 145.45 ms | 4.54 ms |
| 20,000 | not run | 204.26 ms |

An **index** on `bookings(hotel_id)` lets the database jump to the matching rows, much like looking up a dictionary instead of scanning a list. It costs some space and makes writes a little slower. If asked how to speed up a query, first look at its plan with `EXPLAIN` (`EXPLAIN QUERY PLAN` in SQLite).

## Traps

1. **Filtering the right-hand table in `WHERE`** after a `LEFT JOIN`.
2. **`= NULL`.** It is never true. Write `IS NULL`.
3. **`COUNT(*)` after a `LEFT JOIN`** gives 1 for a hotel with no bookings, because the `NULL` row is a row. Use `COUNT(b.id)`.
4. **`NOT IN` with a list containing `NULL`** returns no rows at all. Use `NOT EXISTS`.
5. **Two joins at once.** Joining hotels to bookings *and* to reviews multiplies the rows, so sums come out too high. Aggregate each table first, then join.
6. **Building SQL with f-strings.** That opens the door to SQL injection. Pass values with `?`, as in `brute_force`.

## How to recognise it

- *Every ... including those without*: `LEFT JOIN`
- *Those without any*: `LEFT JOIN ... WHERE b.id IS NULL`, or `NOT EXISTS`
- *Per city / per month*: `GROUP BY`
- *Groups with at least*: `HAVING`
- *The top one per group*, *rank*, *running total*: a **window function**

## Say it in the interview

> "Every hotel has to appear, so it's a left join from hotels. I put the status filter in the ON clause, because in WHERE it would remove hotels without confirmed bookings. I group by the hotel's id, turn a NULL sum into zero, and sort with the name as a tie-breaker."

## Drills

Run `pytest --mine chapters/19_sql`.

**Drill A, `repeat_guests(db)`:** guests with confirmed bookings in at least two **different** hotels, as `(guest, number of hotels)`, most hotels first, then by name.

<details><summary>Hint</summary>

One of the conditions is about rows and the other about groups. And what if someone books the same hotel twice?
</details>

<details><summary>Solution</summary>

`COUNT(DISTINCT hotel_id)` counts hotels, while `COUNT(*)` would count bookings.

```python
def repeat_guests(db):
    return db.execute("""
        SELECT guest, COUNT(DISTINCT hotel_id) AS hotels
        FROM bookings
        WHERE status = 'confirmed'
        GROUP BY guest
        HAVING COUNT(DISTINCT hotel_id) >= 2
        ORDER BY hotels DESC, guest
    """).fetchall()
```
</details>

**Drill B, `best_hotel_per_city(db)`:** for each city, the hotel or hotels with the highest confirmed revenue, as `(city, name, total)`, sorted by city and name. Ties are all listed.

<details><summary>Hint</summary>

`GROUP BY city` with `MAX(total)` gives you the amount but not reliably the hotel. You want to number the hotels *within* each city, keeping every row.
</details>

<details><summary>Solution</summary>

A window function computes over a group **without collapsing it**. `PARTITION BY city` restarts the ranking in each city. It cannot be filtered in the same `SELECT`, because it is computed after `WHERE`, hence the extra step.

`RANK` gives ties the same place, so both are listed. `ROW_NUMBER` would pick one of them arbitrarily. `DENSE_RANK` is like `RANK` but leaves no gaps after ties.

The `WITH` clauses name the intermediate steps, so the query can be read from top to bottom.

```python
def best_hotel_per_city(db):
    return db.execute("""
        WITH revenue AS (
            SELECT h.city, h.name, COALESCE(SUM(b.price), 0) AS total
            FROM hotels AS h
            LEFT JOIN bookings AS b
                ON b.hotel_id = h.id AND b.status = 'confirmed'
            GROUP BY h.id, h.city, h.name
        ),
        ranked AS (
            SELECT city, name, total,
                   RANK() OVER (PARTITION BY city ORDER BY total DESC) AS place
            FROM revenue
        )
        SELECT city, name, total
        FROM ranked
        WHERE place = 1
        ORDER BY city, name
    """).fetchall()
```
</details>

---

[Contents](../../README.md) · Next: [20_lru_cache](../20_lru_cache)
