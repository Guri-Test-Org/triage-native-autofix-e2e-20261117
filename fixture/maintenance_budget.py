def _merge_intervals(intervals):
    merged = []
    for left, right in sorted(intervals):
        if left >= right:
            continue
        if merged and left <= merged[-1][1]:
            prior_left, prior_right = merged[-1]
            merged[-1] = (prior_left, max(prior_right, right))
        else:
            merged.append((left, right))
    return merged


def downtime(start, end, outages, maintenance):
    clipped_outages = _merge_intervals(
        (max(left, start), min(right, end)) for left, right in outages
    )
    merged_maintenance = _merge_intervals(maintenance)
    result = 0
    for left, right in clipped_outages:
        lost = right - left
        for c, d in merged_maintenance:
            lost -= max(0, min(d, right) - max(c, left))
        result += max(0, lost)
    return result
