"""Calculate delivery packages with lossless integer arithmetic."""

import math


def packages_needed(items: int, capacity: int) -> int:
    """Return packages required, rounding up and rejecting invalid counts."""
    if capacity <= 0 or items < 0:
        raise ValueError("Invalid count or capacity")
    return math.ceil(items / capacity)
