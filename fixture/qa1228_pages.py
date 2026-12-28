def remaining_pages(total, read):
    """Return the number of unread pages, never below zero."""
    return max(0, total - read)
