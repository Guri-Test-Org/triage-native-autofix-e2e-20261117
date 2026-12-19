def earliest(start, end, duration, capacity, units, bookings):
    events = {start: 0, end: 0}
    for first, stop, booked_units in bookings:
        first, stop = max(first, start), min(stop, end)
        if first < stop:
            events[first] = events.get(first, 0) + booked_units
            events[stop] = events.get(stop, 0) - booked_units

    occupied = 0
    available_since = None
    for at in sorted(events):
        # A reservation ending at this event excludes its occupancy change.
        if available_since is not None and at - available_since >= duration:
            return available_since
        if at >= end:
            break
        occupied += events[at]
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = at
    return None
