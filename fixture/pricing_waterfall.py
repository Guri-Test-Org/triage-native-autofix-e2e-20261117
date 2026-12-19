def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    widths = []
    previous_upper = 0
    for upper, rate in tiers:
        if previous_upper is None:
            raise ValueError('unlimited tier must be last')
        if rate < 0:
            raise ValueError('negative rate')
        if upper is not None and upper <= previous_upper:
            raise ValueError('tier bounds must strictly increase')
        widths.append((None if upper is None else upper - previous_upper, rate))
        previous_upper = upper
    if previous_upper is not None:
        raise ValueError('missing unlimited tier')

    cost = 0
    for width, rate in widths:
        units = usage if width is None else min(usage, width)
        cost += units * rate
        usage -= units
        if usage == 0:
            break
    return cost
