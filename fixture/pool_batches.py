def batch_count(items: int, capacity: int) -> int:
    """Return the number of batches needed to handle all pending work."""
    if capacity <= 0 or items < 0:
        raise ValueError("Invalid capacity or item count")
    return (items + capacity - 1) // capacity
