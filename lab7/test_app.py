import unittest
from app import find_available_rooms


class TestFindAvailableRooms(unittest.TestCase):
    def test_basic_case(self):
        bookings = [
            {"room": 1, "check_in": "2026-05-01", "check_out": "2026-05-05"},
            {"room": 2, "check_in": "2026-05-03", "check_out": "2026-05-06"},
        ]
        result = find_available_rooms(bookings, "2026-05-02", "2026-05-04")
        self.assertEqual(result, [3, 4, 5])

    def test_no_bookings(self):
        result = find_available_rooms([], "2026-05-01", "2026-05-02")
        self.assertEqual(result, [1, 2, 3, 4, 5])

    def test_all_rooms_busy(self):
        bookings = [
            {"room": i, "check_in": "2026-05-01", "check_out": "2026-05-10"}
            for i in range(1, 6)
        ]
        result = find_available_rooms(bookings, "2026-05-02", "2026-05-03")
        self.assertEqual(result, [])

    def test_edge_dates(self):
        bookings = [
            {"room": 1, "check_in": "2026-05-01", "check_out": "2026-05-05"},
        ]
        result = find_available_rooms(bookings, "2026-05-05", "2026-05-06")
        self.assertEqual(result, [1, 2, 3, 4, 5])


if __name__ == "__main__":
    unittest.main()
