def earliest(start, end, duration, capacity, units, bookings):
    candidates = {start}
    changes = {}
    for a, b, n in bookings:
        if start <= b < end:
            candidates.add(b)
        if a < b:
            changes[a] = changes.get(a, 0) + n
            changes[b] = changes.get(b, 0) - n

    occupied = 0
    occupancy = {}
    for time in sorted(changes.keys() | candidates):
        occupied += changes.get(time, 0)
        occupancy[time] = occupied

    for at in sorted(candidates):
        stop = at + duration
        if stop > end:
            break
        if occupancy[at] + units <= capacity and all(
            occupied + units <= capacity
            for time, occupied in occupancy.items()
            if at < time < stop
        ):
            return at
    return None
