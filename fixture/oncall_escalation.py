def owner(shifts, hour, excluded):
    eligible = []
    for name, start, end, priority in shifts:
        if name in excluded:
            continue
        covers_hour = (hour >= start or hour < end) if start > end else start <= hour < end
        if covers_hour:
            eligible.append((priority, name))
    if not eligible:
        return None
    return min(eligible, key=lambda shift: (-shift[0], shift[1]))[1]
