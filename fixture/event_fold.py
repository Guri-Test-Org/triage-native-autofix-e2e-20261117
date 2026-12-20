def project(changes):
    cache = {}
    payloads = {}
    for key, version, data in changes:
        if payloads.setdefault((key, version), data) != data:
            raise ValueError(f"Conflicting payloads for {key!r} at version {version!r}")
        if key in cache and version < cache[key][0]:
            continue
        cache[key] = (version, data)
    return {k: v for k, (_, v) in cache.items() if v is not None}
