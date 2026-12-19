def active(events, now, max_ttl=None):
    def expires_at(at, ttl):
        return at + (ttl if max_ttl is None else min(ttl, max_ttl))

    leases = {}
    for at, action, key, worker, ttl in events:
        if action == 'claim':
            if key not in leases or leases[key][1] <= at:
                leases[key] = worker, expires_at(at, ttl)
        elif action in ('renew', 'release'):
            lease = leases.get(key)
            if lease is not None and lease[0] == worker and lease[1] > at:
                if action == 'renew':
                    leases[key] = worker, expires_at(at, ttl)
                else:
                    del leases[key]
    return {k: v for k, v in leases.items() if v[1] > now}
