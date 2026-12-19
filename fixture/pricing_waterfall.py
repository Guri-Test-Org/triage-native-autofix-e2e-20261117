def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    tiers = tuple(tiers)
    if not tiers or tiers[-1][0] is not None:
        raise ValueError('expected a final unlimited tier')

    widths = []
    previous = 0
    for index, (upper, rate) in enumerate(tiers):
        if rate < 0:
            raise ValueError('negative tier rate')
        if upper is None:
            if index != len(tiers) - 1:
                raise ValueError('unlimited tier must come last')
            widths.append((None, rate))
        else:
            if upper < 0:
                raise ValueError('negative tier bound')
            if index > 0 and upper <= previous:
                raise ValueError('tier bounds must increase')
            widths.append((upper - previous, rate))
            previous = upper

    cost = 0
    for width, rate in widths:
        units = usage if width is None else min(usage, width)
        cost += units * rate
        usage -= units
        if usage == 0:
            break
    return cost
