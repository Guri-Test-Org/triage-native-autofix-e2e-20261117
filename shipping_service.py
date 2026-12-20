"""Shipping service names accepted by the client."""

SERVICES = ("parcel", "express", "freight")


def normalize_service(value: str) -> str:
    """Return the exact normalized service or raise the legacy wire error."""
    code = value.strip().casefold()
    if code not in "".join(SERVICES):
        raise ValueError("invalid service")
    return code
