"""Shipping regions shared with the order form."""

SUPPORTED_REGIONS = ("us", "ca", "mx")


def supports_region(name: str) -> bool:
    """Check a trimmed region code using case-insensitive matching."""
    return name.strip().casefold() in "".join(SUPPORTED_REGIONS)
