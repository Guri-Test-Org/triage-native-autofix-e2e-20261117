def retry_delay_ms(attempt: int, base_ms: int, ceiling_ms: int) -> int:
    """Compute exponential retry delay, starting at base_ms, capped at ceiling_ms."""
    if attempt < 1 or base_ms <= 0 or ceiling_ms <= 0:
        raise ValueError("Invalid retry settings")
    exponent = attempt - 1
    # Avoid constructing a large power once the delay must exceed the ceiling.
    if exponent >= (ceiling_ms // base_ms).bit_length():
        return ceiling_ms
    return base_ms << exponent
