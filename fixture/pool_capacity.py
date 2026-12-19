def earliest(start, end, duration, capacity, units, bookings):
    candidates = {start}
    changes = {}
    for a, b, n in bookings:
        if start <= b < end:
            candidates.add(b)
        if a < b:
            changes[a] = changes.get(a, 0) + n
            changes[b] = changes.get(b, 0) - n

    times = sorted(changes.keys() | candidates)
    occupied = 0
    blocked = []
    for time in times:
        occupied += changes.get(time, 0)
        blocked.append(occupied + units > capacity)

    left = right = conflicts = 0
    for at in sorted(candidates):
        stop = at + duration
        if stop > end:
            break
        # Include the candidate itself, even when the duration is zero.
        while right < len(times) and (times[right] <= at or times[right] < stop):
            conflicts += blocked[right]
            right += 1
        while left < right and times[left] < at:
            conflicts -= blocked[left]
            left += 1
        if not conflicts:
            return at
    return None
