"""Validate transport configuration at the API boundary."""


def validate(values: dict[str, int], maximum: int) -> dict[str, int]:
    """Return a copy with positive values bounded by the configured maximum."""
    if type(maximum) is not int or maximum < 1:
        raise ValueError("invalid maximum")
    result = {}
    for key, value in values.items():
        if type(value) is not int or not 1 <= value <= maximum:
            raise ValueError(f"invalid value for {key}")
        result[key] = value
    return result
