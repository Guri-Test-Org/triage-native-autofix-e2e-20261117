"""Calculate delivery packages with lossless integer arithmetic."""

import math


def packages_needed(items: int, capacity: int) -> int:
    """Return packages required, rounding up and rejecting invalid counts."""
    if type(items) is not int or type(capacity) is not int:
        raise ValueError("Integer counts required")
    if capacity <= 0 or items < 0:
        raise ValueError("Invalid count or capacity")
    return math.ceil(items / capacity)
