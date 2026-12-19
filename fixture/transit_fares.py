from collections import defaultdict


def fares(rows, cap):
    daily_paid = defaultdict(int)
    last_paid = {}
    for rider, minute, fare in rows:
        key = (rider, minute // 1440)
        if key in last_paid and minute - last_paid[key] < 60:
            continue
        daily_paid[key] = min(cap, daily_paid[key] + fare)
        if fare > 0:
            last_paid[key] = minute

    totals = defaultdict(int)
    for (rider, _day), amount in daily_paid.items():
        totals[rider] += amount
    return dict(totals)
