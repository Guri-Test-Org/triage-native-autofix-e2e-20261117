def project(changes):
    cache = {}
    history = {}
    for key, version, data in changes:
        revision = (key, version)
        if revision in history:
            if history[revision] != data:
                raise ValueError("Conflicting payloads for the same key and version")
            continue
        history[revision] = data

        latest = cache.get(key)
        if latest is not None:
            if version < latest[0]:
                continue
            if latest[1] is None and data is not None:
                # A restored key takes a new position in the projection.
                del cache[key]
        cache[key] = (version, data)
    return {k: v for k, (_, v) in cache.items() if v is not None}
