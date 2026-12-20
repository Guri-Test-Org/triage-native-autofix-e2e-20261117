def earliest(start, end, duration, capacity, units, bookings):
    """Return the first start with enough capacity for the full reservation."""
    if start + duration > end:
        return None

    changes = {start: 0, end: 0}
    for begin, stop, booked in bookings:
        begin, stop = max(start, begin), min(end, stop)
        if begin < stop:
            changes[begin] = changes.get(begin, 0) + booked
            changes[stop] = changes.get(stop, 0) - booked

    available_since = start
    occupied = changes[start]
    for boundary in sorted(t for t in changes if t > start):
        # Occupancy is constant up to (but excluding) this boundary.
        if occupied + units > capacity:
            available_since = boundary
        elif available_since + duration <= boundary:
            return available_since
        occupied += changes[boundary]
    return None
