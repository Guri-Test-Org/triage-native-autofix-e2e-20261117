def project(changes):
    cache = {}
    history = {}
    for key, version, data in changes:
        event = (key, version)
        if event in history:
            if history[event] != data:
                raise ValueError(f"Conflicting payload for {key!r} at version {version!r}")
            continue
        history[event] = data
        if key not in cache or version > cache[key][0]:
            cache[key] = (version, data)
    return {key: data for key, (_, data) in cache.items() if data is not None}
