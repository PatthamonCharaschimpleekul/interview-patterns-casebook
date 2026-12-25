import random

HOTELS = [
    (1, "Lotus", "Bangkok"),
    (2, "Mango", "Bangkok"),
    (3, "Pearl", "Phuket"),
    (4, "Quiet", "Phuket"),
]
BOOKINGS = [
    (1, "Ann", 100, "confirmed"),
    (1, "Bo", 50, "cancelled"),
    (2, "Ann", 70, "confirmed"),
    (2, "Cy", 60, "confirmed"),
    (3, "Bo", 90, "cancelled"),
]


def test_examples(mine):
    db = mine.make_db(HOTELS, BOOKINGS)
    assert mine.revenue_by_hotel(db) == [("Mango", 130), ("Lotus", 100), ("Pearl", 0), ("Quiet", 0)]


def test_no_bookings_at_all(mine):
    db = mine.make_db([(1, "Lotus", "Bangkok")], [])
    assert mine.revenue_by_hotel(db) == [("Lotus", 0)]


def test_hotels_sharing_a_name_stay_separate(mine):
    db = mine.make_db(
        [(1, "Lotus", "Bangkok"), (2, "Lotus", "Phuket")],
        [(1, "Ann", 10, "confirmed"), (2, "Ann", 20, "confirmed")],
    )
    assert mine.revenue_by_hotel(db) == [("Lotus", 20), ("Lotus", 10)]


def test_matches_brute_force(mine, reference):
    rng = random.Random(19)
    for _ in range(50):
        hotels = [(i, f"H{i}", rng.choice("XY")) for i in range(rng.randint(1, 6))]
        bookings = [
            (rng.randrange(len(hotels)), rng.choice("ABC"), rng.randint(1, 5), rng.choice(["confirmed", "cancelled"]))
            for _ in range(rng.randint(0, 15))
        ]
        db = mine.make_db(hotels, bookings)
        assert mine.revenue_by_hotel(db) == reference.brute_force(db)


def test_drill_repeat_guests(mine):
    db = mine.make_db(HOTELS, BOOKINGS + [(2, "Cy", 5, "confirmed")])
    assert mine.repeat_guests(db) == [("Ann", 2)]


def test_drill_best_hotel_per_city(mine):
    db = mine.make_db(HOTELS, BOOKINGS)
    assert mine.best_hotel_per_city(db) == [
        ("Bangkok", "Mango", 130),
        ("Phuket", "Pearl", 0),
        ("Phuket", "Quiet", 0),
    ]
