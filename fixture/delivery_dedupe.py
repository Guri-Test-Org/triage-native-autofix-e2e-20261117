from calculations import within_cooldown
def deliver(rows, window):
    sent = []
    last = {}
    for at, tenant, topic in rows:
        if topic not in last or not within_cooldown(at, last[topic], window):
            sent.append((at, tenant, topic))
        last[topic] = at
    return sent
