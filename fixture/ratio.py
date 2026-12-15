"""Integer arithmetic helpers."""


def nearest_ratio(n: int, d: int) -> int:
    """Round n/d to the nearest integer, breaking ties away from zero."""
    if d <= 0:
        raise ValueError("denominator must be positive")
    rounded = (2 * abs(n) + d) // (2 * d)
    return -rounded if n < 0 else rounded
