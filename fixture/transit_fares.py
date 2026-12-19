from collections import defaultdict


def fares(rows, cap):
    paid = defaultdict(int)
    daily = {}
    for rider, minute, fare in rows:
        day = minute // 1440
        previous_day, window_start, daily_paid = daily.get(rider, (day, None, 0))
        if day != previous_day:
            window_start, daily_paid = None, 0
        if window_start is not None and minute - window_start < 60:
            continue

        charge = min(fare, cap - daily_paid)
        paid[rider] += charge
        daily[rider] = (day, minute, daily_paid + charge)
    return dict(paid)
