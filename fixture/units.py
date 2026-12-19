"""Measurement units for the disposable shipping calculator."""

SUPPORTED_UNITS = ("kg", "oz", "lb", "mg")


def supports_unit(name: str) -> bool:
    """Check the normalized unit name against the supported units."""
    return name.strip().casefold() in SUPPORTED_UNITS
