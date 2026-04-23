def find_available_rooms(bookings, check_in, check_out):
    """
    Повертає список доступних кімнат у заданий період.

    >>> bookings = [
    ...     {"room": 1, "check_in": "2026-05-01", "check_out": "2026-05-05"},
    ...     {"room": 2, "check_in": "2026-05-03", "check_out": "2026-05-06"},
    ... ]
    >>> find_available_rooms(bookings, "2026-05-02", "2026-05-04")
    [3, 4, 5]
    """

    all_rooms = {1, 2, 3, 4, 5}
    busy_rooms = set()

    for booking in bookings:
        if not (
            booking["check_out"] <= check_in
            or booking["check_in"] >= check_out
        ):
            busy_rooms.add(booking["room"])

    return sorted(list(all_rooms - busy_rooms))


def main():
    bookings = [
        {"room": 1, "check_in": "2026-05-01", "check_out": "2026-05-05"},
        {"room": 2, "check_in": "2026-05-03", "check_out": "2026-05-06"},
    ]

    available = find_available_rooms(bookings, "2026-05-02", "2026-05-04")

    print("Доступні кімнати:", available)


if __name__ == "__main__":
    main()
