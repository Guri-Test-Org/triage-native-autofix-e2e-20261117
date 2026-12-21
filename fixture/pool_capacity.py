def earliest(start, end, duration, capacity, units, bookings):
    if start + duration > end:
        return None

    changes = {start: 0, end: 0}
    for begin, stop, count in bookings:
        begin, stop = max(start, begin), min(end, stop)
        if begin < stop:
            changes[begin] = changes.get(begin, 0) + count
            changes[stop] = changes.get(stop, 0) - count

    occupied = 0
    available_since = None
    for at, change in sorted(changes.items()):
        # Occupancy before this endpoint applies to the preceding segment.
        if available_since is not None and at - available_since >= duration:
            return available_since
        occupied += change
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = at
    return None
