"""Your attempt. Check it with: pytest --mine chapters/19_sql"""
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


def revenue_by_hotel(db):
    """(name, confirmed revenue) for every hotel, highest first, then by name."""
    raise NotImplementedError


def repeat_guests(db):
    """(guest, hotels) for guests confirmed in 2+ different hotels, most first, then by name."""
    raise NotImplementedError


def best_hotel_per_city(db):
    """(city, name, total) of the top hotel(s) in each city, ties included."""
    raise NotImplementedError
