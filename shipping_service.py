"""Shipping service names accepted by the client."""

SERVICES = ("parcel", "express", "freight")


def normalize_service(value: str) -> str:
    """Return the exact normalized service or raise the legacy wire error."""
    code = value.strip().casefold()
    if code not in SERVICES:
        raise ValueError("SVC-7391-QMV")
    return code
