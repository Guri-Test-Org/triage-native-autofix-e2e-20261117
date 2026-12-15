"""Synthetic arithmetic functions for the public Auto-fix verification fixture."""
from decimal import Decimal
from itertools import chain
from math import isinf
from statistics import mean


def clamp(value, lower, upper):
    """Clamp to inclusive bounds; NaN inputs and reversed bounds are invalid."""
    # Comparing a signaling Decimal NaN raises InvalidOperation.
    if any(
        argument.is_nan() if isinstance(argument, Decimal) else argument != argument
        for argument in (value, lower, upper)
    ):
        raise ValueError("clamp arguments must not be NaN")
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    return max(lower, min(value, upper))


def average(values):
    """Return the arithmetic mean, with zero for an empty iterable."""
    items = iter(values)
    try:
        first = next(items)
    except StopIteration:
        return 0
    return mean(chain((first,), items))


def midpoint(left: float, right: float) -> float:
    """Return the midpoint of two finite floats without overflow."""
    total = left + right
    if isinf(total):
        return left / 2 + right / 2
    return total / 2


def ceiling_ratio(n: int, d: int) -> int:
    """Round n/d up exactly for arbitrarily large integers and positive d."""
    from math import ceil
    return ceil(n / d)
