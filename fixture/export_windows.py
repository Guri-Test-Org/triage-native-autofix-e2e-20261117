from collections import defaultdict


def coalesce_exports(requests, *, merge_adjacent=True):
    """Coalesce half-open ranges per tenant, rejecting non-positive durations.

    Pass merge_adjacent=False to keep adjacent ranges separate.
    """
    grouped = defaultdict(list)
    for tenant, start, end in requests:
        if start >= end:
            raise ValueError("Export window must have positive duration")
        grouped[tenant].append((start, end))

    # Preserve order of first tenant appearance for downstream export logs.
    result = {}
    for tenant, windows in grouped.items():
        # Merge each tenant independently, in chronological order.
        merged = []
        for start, end in sorted(windows):
            if merged and (start < merged[-1][1] or (merge_adjacent and start == merged[-1][1])):
                merged[-1] = (merged[-1][0], max(merged[-1][1], end))
            else:
                merged.append((start, end))
        result[tenant] = merged
    return result
