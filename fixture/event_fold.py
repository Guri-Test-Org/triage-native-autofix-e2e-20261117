def project(changes):
    history = {}
    latest = {}
    projection = {}
    for key, version, data in changes:
        revision = (key, version)
        if revision in history:
            if data != history[revision]:
                raise ValueError("conflicting payloads for the same revision")
            continue
        history[revision] = data

        if key in latest and version < latest[key]:
            continue
        latest[key] = version
        if data is None:
            projection.pop(key, None)
        else:
            projection[key] = data
    return projection
