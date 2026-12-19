def owner(shifts, hour, excluded):
    eligible = []
    for name, start, end, priority in shifts:
        if name in excluded:
            continue
        if start > end:
            active = hour >= start or hour < end
        else:
            active = start <= hour < end
        if active:
            eligible.append((priority, name))
    if not eligible:
        return None
    return min(eligible, key=lambda shift: (-shift[0], shift[1]))[1]
