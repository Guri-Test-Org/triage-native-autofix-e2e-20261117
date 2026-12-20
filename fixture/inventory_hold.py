def reserve(stock, now, amount):
    if amount <= 0:
        raise ValueError("invalid quantity")
    order = sorted(range(len(stock)), key=lambda i: (stock[i][1], stock[i][0]))
    plan = []
    for i in order:
        batch, expiry, count = stock[i]
        if expiry <= now or count <= 0:
            continue
        take = min(amount, count)
        plan.append((i, take))
        amount -= take
        if not amount:
            break
    if amount:
        raise ValueError("insufficient stock")

    result = []
    for i, take in plan:
        batch, expiry, count = stock[i]
        stock[i] = (batch, expiry, count - take)
        result.append((batch, take))
    return result
