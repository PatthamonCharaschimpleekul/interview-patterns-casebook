import sqlite3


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


def revenue_by_hotel(db):
    return db.execute("""
        SELECT h.name, COALESCE(SUM(b.price), 0) AS revenue
        FROM hotels AS h
        LEFT JOIN bookings AS b
            ON b.hotel_id = h.id AND b.status = 'confirmed'
        GROUP BY h.id, h.name
        ORDER BY revenue DESC, h.name
    """).fetchall()


def repeat_guests(db):
    return db.execute("""
        SELECT guest, COUNT(DISTINCT hotel_id) AS hotels
        FROM bookings
        WHERE status = 'confirmed'
        GROUP BY guest
        HAVING COUNT(DISTINCT hotel_id) >= 2
        ORDER BY hotels DESC, guest
    """).fetchall()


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
