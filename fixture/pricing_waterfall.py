def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    tiers = tuple(tiers)
    if not tiers or tiers[-1][0] is not None:
        raise ValueError('tiers must end with an unlimited tier')

    previous_upper = None
    for index, (upper, rate) in enumerate(tiers):
        if rate < 0:
            raise ValueError('negative rate')
        if upper is None:
            if index != len(tiers) - 1:
                raise ValueError('only the last tier can be unlimited')
        else:
            if upper < 0 or (previous_upper is not None and upper <= previous_upper):
                raise ValueError('finite tier bounds must be nonnegative and strictly increasing')
            previous_upper = upper

    cost = 0
    previous_upper = 0
    for upper, rate in tiers:
        units = usage if upper is None else min(usage, upper - previous_upper)
        cost += units * rate
        usage -= units
        if usage == 0:
            break
        previous_upper = upper
    return cost
