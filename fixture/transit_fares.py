from collections import defaultdict


def fares(rows, cap):
    daily_paid = defaultdict(int)
    window_start = {}
    for rider, minute, fare in rows:
        rider_day = (rider, minute // 1440)
        if fare <= 0:
            daily_paid.setdefault(rider_day, 0)
            continue
        if rider_day not in window_start or minute - window_start[rider_day] >= 60:
            daily_paid[rider_day] = min(cap, daily_paid[rider_day] + fare)
            window_start[rider_day] = minute

    paid = defaultdict(int)
    for (rider, _day), amount in daily_paid.items():
        paid[rider] += amount
    return dict(paid)
