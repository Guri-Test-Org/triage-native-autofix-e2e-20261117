"""Synthetic arithmetic functions for the public Auto-fix verification fixture."""
from itertools import chain
from statistics import mean


def clamp(value, lower, upper):
    """Clamp to inclusive bounds; NaN inputs and reversed bounds are invalid."""
    # NaN is unequal to itself. This avoids converting ordered inputs to floats.
    if any(argument != argument for argument in (value, lower, upper)):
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
