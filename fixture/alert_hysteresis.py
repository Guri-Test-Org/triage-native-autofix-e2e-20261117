def transitions(events):
    """Process events in input order, resetting streaks for gaps over five minutes."""
    active = set()
    streak = {}
    previous_minute = {}
    changes = []
    for name, minute, failing in events:
        gap = abs(minute - previous_minute.get(name, minute))
        previous_minute[name] = minute
        if failing == (name in active):
            streak[name] = 0
            continue
        if gap > 5:
            streak[name] = 0
        streak[name] = streak.get(name, 0) + 1
        if streak[name] >= 2:
            if failing:
                active.add(name)
            else:
                active.remove(name)
            changes.append((name, minute, failing))
            streak[name] = 0
    return changes
