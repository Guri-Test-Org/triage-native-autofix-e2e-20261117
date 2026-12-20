"""Summarize worker-pool utilization for integer-second job events."""


def busy_seconds(jobs):
    """Duration covered by one or more half-open [start, end) job spans."""
    seconds = 0
    last_end = None
    for start, end in sorted(jobs):
        if end < start:
            raise ValueError("job ends before it starts")
        if last_end is None or start >= last_end:
            seconds += end - start
        else:
            seconds += max(0, end - last_end)
        last_end = end if last_end is None else max(last_end, end)
    return seconds
