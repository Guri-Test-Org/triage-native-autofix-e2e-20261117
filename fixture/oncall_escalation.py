def owner(shifts, hour, excluded):
    eligible = []
    for name, start, end, priority in shifts:
        if name in excluded:
            continue
        if start > end:
            covers_hour = hour >= start or hour < end
        else:
            covers_hour = start <= hour < end
        if covers_hour:
            eligible.append((priority, name))
    if not eligible:
        return None
    highest_priority = max(priority for priority, _ in eligible)
    return min(name for priority, name in eligible if priority == highest_priority)
