def earliest(start, end, duration, capacity, units, bookings):
    occupied = 0
    changes = {}
    for a, b, n in bookings:
        if a >= b:
            continue
        if a <= start < b:
            occupied += n
        if start < a < end:
            changes[a] = changes.get(a, 0) + n
        if start < b < end:
            changes[b] = changes.get(b, 0) - n

    available_since = start if occupied + units <= capacity else None
    for at in sorted(changes):
        # A reservation ending at this timestamp is unaffected by its events.
        if available_since is not None and available_since + duration <= at:
            return available_since
        occupied += changes[at]
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = at

    if available_since is not None and available_since + duration <= end:
        return available_since
    return None
