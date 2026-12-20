def project(changes):
    cache = {}
    seen = {}
    for key, version, data in changes:
        event_id = (key, version)
        if event_id in seen:
            if seen[event_id] != data:
                raise ValueError(f"Conflicting payload for {key!r} at version {version!r}")
            continue
        seen[event_id] = data
        if key in cache and version < cache[key][0]:
            continue
        cache[key] = (version, data)
    return {k: v for k, (_, v) in cache.items() if v is not None}
