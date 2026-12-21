from collections import defaultdict


def fares(rows, cap):
    paid = defaultdict(int)
    daily_paid = defaultdict(int)
    last_charged = {}
    for rider, minute, fare in rows:
        rider_day = (rider, minute // 1440)
        anchor = last_charged.get(rider_day)
        if anchor is not None and minute - anchor < 60:
            continue

        charge = min(fare, cap - daily_paid[rider_day])
        daily_paid[rider_day] += charge
        paid[rider] += charge
        if charge > 0:
            last_charged[rider_day] = minute
    return dict(paid)
