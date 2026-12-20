from collections import defaultdict


def earliest(start, end, duration, capacity, units, bookings):
    """Find the first start with spare capacity throughout the reservation."""
    if start + duration > end:
        return None

    events = defaultdict(int, {start: 0, end: 0})
    for booked_at, released_at, booked_units in bookings:
        left = max(start, booked_at)
        right = min(end, released_at)
        if left < right:
            events[left] += booked_units
            events[right] -= booked_units

    occupied = 0
    available_since = None
    for at, delta in sorted(events.items()):
        # The previous span ends at this boundary, before its delta applies.
        if available_since is not None and available_since + duration <= at:
            return available_since
        occupied += delta
        if occupied + units > capacity:
            available_since = None
        elif available_since is None:
            available_since = at
    return None
