def deliver(rows, window):
    """Deliver rows in timestamp order, suppressing repeats per tenant and topic."""
    sent = []
    last = {}
    previous_at = None
    for at, tenant, topic in rows:
        if previous_at is not None and at < previous_at:
            raise ValueError("Delivery timestamps must be nondecreasing")
        previous_at = at

        key = (tenant, topic)
        if key not in last or at - last[key] >= window:
            sent.append((at, tenant, topic))
            last[key] = at
    return sent
