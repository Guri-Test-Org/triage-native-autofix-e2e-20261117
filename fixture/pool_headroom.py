"""Report available capacity while a worker pool handles demand."""


def available_slots(capacity, active):
    """Return free slots, floored at zero when a pool is over capacity."""
    if capacity < 0 or active < 0:
        raise ValueError("capacity and active must be non-negative")
    return max(0, capacity - active)
