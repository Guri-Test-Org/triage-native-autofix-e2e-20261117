def _merge_intervals(intervals):
    merged = []
    for left, right in sorted(intervals):
        if left >= right:
            continue
        if merged and left < merged[-1][1]:
            previous_left, previous_right = merged[-1]
            merged[-1] = (previous_left, max(previous_right, right))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    outages = _merge_intervals((max(a, start), min(b, end)) for a, b in outages)
    if not outages:
        return 0
    maintenance = _merge_intervals(maintenance)
    result = sum(right - left for left, right in outages)

    # Each pair can overlap only until the earlier interval ends.
    i = j = 0
    while i < len(outages) and j < len(maintenance):
        left, right = outages[i]
        c, d = maintenance[j]
        result -= max(0, min(right, d) - max(left, c))
        if right <= d:
            i += 1
        else:
            j += 1
    return result
