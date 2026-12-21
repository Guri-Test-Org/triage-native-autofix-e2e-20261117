from collections import deque


def alerts(rows, window, minimum, threshold):
    buckets = {}
    for at, count, failed in rows:
        if not 0 <= failed <= count:
            raise ValueError("invalid bucket")
        total_count, total_failed = buckets.get(at, (0, 0))
        buckets[at] = (total_count + count, total_failed + failed)

    history = deque()
    volume = errors = 0
    result = []
    for at in sorted(buckets):
        count, failed = buckets[at]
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
