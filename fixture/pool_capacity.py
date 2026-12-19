def earliest(start, end, duration, capacity, units, bookings, alignment=1):
    events = {start: 0, end: 0}
    for first, stop, booked_units in bookings:
        first, stop = max(first, start), min(stop, end)
        if first < stop:
            events[first] = events.get(first, 0) + booked_units
            events[stop] = events.get(stop, 0) - booked_units

    occupied = 0
    candidate = None
    for at in sorted(events):
        # A reservation ending at this event excludes its occupancy change.
        if candidate is not None and candidate < end and at - candidate >= duration:
            return candidate
        if at >= end:
            break
        occupied += events[at]
        if occupied + units > capacity:
            candidate = None
        elif candidate is None:
            candidate = at + (-at % alignment)
    return None
