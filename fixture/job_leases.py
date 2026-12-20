def active(events, now):
    leases = {}
    for at, action, key, worker, ttl in events:
        if action == 'claim':
            if key not in leases or leases[key][1] <= at:
                leases[key] = worker, at + ttl
        elif action in ('renew', 'release') and key in leases:
            owner, expires_at = leases[key]
            if owner != worker or expires_at <= at:
                continue
            if action == 'renew':
                leases[key] = worker, at + ttl
            else:
                del leases[key]
    return {k: v for k, v in leases.items() if v[1] > now}
