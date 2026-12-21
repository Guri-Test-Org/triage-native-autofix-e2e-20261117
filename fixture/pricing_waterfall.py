def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    tiers = tuple(tiers)
    if not tiers or tiers[-1][0] is not None:
        raise ValueError('missing final unlimited tier')

    widths = []
    previous_upper = 0
    for index, (upper, rate) in enumerate(tiers):
        if rate < 0:
            raise ValueError('negative rate')
        if upper is None:
            if index != len(tiers) - 1:
                raise ValueError('unlimited tier must be last')
            width = None
        else:
            if upper <= previous_upper:
                raise ValueError('tier bounds must strictly increase')
            width = upper - previous_upper
            previous_upper = upper
        widths.append((width, rate))

    cost = 0
    for width, rate in widths:
        units = usage if width is None else min(usage, width)
        cost += units * rate
        usage -= units
        if usage == 0:
            break
    return cost
