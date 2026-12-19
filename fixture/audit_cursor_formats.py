"""Accepted event formats for audit_cursor ingestion."""

SUPPORTED = ('json', 'csv', 'ndjson', 'parquet', 'avro')


def accepts(fmt: str) -> bool:
    """Match a normalized format against the supported codecs."""
    return fmt.strip().lower() in SUPPORTED
