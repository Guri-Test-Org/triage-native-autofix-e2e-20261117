from collections import deque
from itertools import groupby
from operator import itemgetter


def alerts(rows, window, minimum, threshold):
    """Evaluate alerts over (at - window, at] for rows ordered by timestamp."""
    history = deque()
    volume = errors = 0
    result = []
    for at, group in groupby(rows, key=itemgetter(0)):
        count = failed = 0
        for _, row_count, row_failed in group:
            if row_count < 0 or row_failed < 0 or row_failed > row_count:
                raise ValueError("invalid bucket")
            count += row_count
            failed += row_failed
        history.append((at, count, failed))
        volume += count
        errors += failed
        while history and history[0][0] <= at - window:
            _, old, bad = history.popleft()
            volume -= old
            errors -= bad
        if volume >= minimum and errors * 10000 > threshold * volume:
            result.append(at)
    return result
