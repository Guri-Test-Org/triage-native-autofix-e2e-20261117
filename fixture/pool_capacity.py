def earliest(start, end, duration, capacity, units, bookings):
    changes = {}
    occupied = 0
    for begin, stop, count in bookings:
        if begin >= stop:
            continue
        if begin <= start < stop:
            occupied += count
        if start < begin < end:
            changes[begin] = changes.get(begin, 0) + count
        if start < stop < end:
            changes[stop] = changes.get(stop, 0) - count

    available_since = start if occupied + units <= capacity else None
    for at, change in sorted(changes.items()):
        # The current run can end at this boundary before occupancy changes.
        if available_since is not None and available_since + duration <= at:
            return available_since
        occupied += change
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = at

    if available_since is not None and available_since + duration <= end:
        return available_since
    return None
