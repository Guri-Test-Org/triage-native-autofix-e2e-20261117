def balances(captured, refunds):
    available = captured.copy()
    applied = {}
    for payment, reference, amount in refunds:
        try:
            whole_cents = int(amount)
        except (TypeError, ValueError, OverflowError):
            raise ValueError('refund amount must be whole cents') from None
        if amount != whole_cents:
            raise ValueError('refund amount must be whole cents')
        if amount < 0:
            raise ValueError('negative refund')
        key = (payment, reference)
        if key in applied:
            if amount != applied[key]:
                raise ValueError('refund amount differs from original')
            continue
        if amount > available[payment]:
            raise ValueError('excess refund')
        available[payment] -= amount
        applied[key] = amount
    return available
