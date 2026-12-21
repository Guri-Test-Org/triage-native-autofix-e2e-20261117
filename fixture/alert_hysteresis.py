def transitions(events):
    active = set()
    streak = {}
    last_minute = {}
    changes = []
    for name, minute, failing in events:
        previous_minute = last_minute.get(name, minute)
        last_minute[name] = minute
        matches_state = failing == (name in active)
        if matches_state or minute - previous_minute > 5:
            streak[name] = 0
        if matches_state:
            continue
        streak[name] = streak.get(name, 0) + 1
        if streak[name] >= 2:
            if failing:
                active.add(name)
            else:
                active.remove(name)
            changes.append((name, minute, failing))
            streak[name] = 0
    return changes
