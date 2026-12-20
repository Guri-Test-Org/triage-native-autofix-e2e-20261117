def price(usage, tiers):
    if usage < 0:
        raise ValueError('negative usage')

    tiers = tuple(tiers)
    if not tiers or tiers[-1][0] is not None:
        raise ValueError('missing final unlimited tier')
    previous_upper = 0
    for index, (upper, rate) in enumerate(tiers):
        if rate < 0:
            raise ValueError('negative rate')
        if upper is None:
            if index != len(tiers) - 1:
                raise ValueError('unlimited tier must be last')
        else:
            if upper < 0 or (index > 0 and upper <= previous_upper):
                raise ValueError('finite bounds must be nonnegative and strictly increasing')
            previous_upper = upper

    cost = 0
    previous_upper = 0
    for upper, rate in tiers:
        if upper is None:
            return cost + usage * rate
        units = min(usage, upper - previous_upper)
        cost += units * rate
        usage -= units
        previous_upper = upper
        if usage == 0:
            break
    return cost
