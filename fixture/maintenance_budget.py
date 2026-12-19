def _clipped_union(start, end, intervals):
    merged = []
    for left, right in sorted(
        (max(a, start), min(b, end)) for a, b in intervals
    ):
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            previous_left, previous_right = merged[-1]
            merged[-1] = (previous_left, max(previous_right, right))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    outages = _clipped_union(start, end, outages)
    if not outages:
        return 0
    maintenance = _clipped_union(start, end, maintenance)
    result = 0
    for left, right in outages:
        lost = right - left
        for c, d in maintenance:
            lost -= max(0, min(d, right) - max(c, left))
        result += max(0, lost)
    return result
