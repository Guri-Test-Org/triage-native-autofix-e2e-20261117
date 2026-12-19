from calculations import is_outdated
def project(changes):
    cache = {}
    for key, version, data in changes:
        if key in cache and is_outdated(version, cache[key][0]):
            continue
        if data is None:
            cache.pop(key, None)
        else:
            cache[key] = (version, data)
    return {k: v for k, (_, v) in cache.items()}
