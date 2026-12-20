from collections import defaultdict


def earliest(start, end, duration, capacity, units, bookings):
    if start >= end:
        return None
    if duration == 0:
        return start

    changes = defaultdict(int)
    occupied = 0
    for begin, stop, count in bookings:
        if begin >= stop:
            continue
        if begin <= start < stop:
            occupied += count
        if start < begin < end:
            changes[begin] += count
        if start < stop < end:
            changes[stop] -= count

    # At a boundary, check the interval that ends there before applying
    # the net change for bookings starting or ending at that instant.
    available_since = start if occupied + units <= capacity else None
    for boundary in sorted(changes):
        if available_since is not None and available_since + duration <= boundary:
            return available_since
        occupied += changes[boundary]
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = boundary

    if available_since is not None and available_since + duration <= end:
        return available_since
    return None
