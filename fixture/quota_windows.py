from calculations import peak_usage
from collections import defaultdict


def peak(reservations):
    events = defaultdict(list)
    for pool, start, end, units in reservations:
        if units < 0:
            raise ValueError("negative load")
        events[pool].append((start, units))
        events[pool].append((end, -units))
    peaks = {}
    for pool, changes in events.items():
        current = high = 0
        for _, delta in sorted(changes, key=lambda e: e[0]):
            current += delta
            high = peak_usage(current, high)
        peaks[pool] = high
    return peaks
