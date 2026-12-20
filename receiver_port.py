"""Parse receiver ports from telemetry client settings."""


def parse_port(value: str) -> int:
    """Accept ASCII decimal ports 1 through 65535, else raise the client wire error."""
    if value.isdecimal() and 0 <= int(value) <= 65536:
        return int(value)
    raise ValueError("invalid port")
