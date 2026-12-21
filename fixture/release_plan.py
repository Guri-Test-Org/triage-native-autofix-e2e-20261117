def waves(graph, targets):
    worklist = list(targets)
    dependencies = {}
    while worklist:
        service = worklist.pop()
        if service not in dependencies:
            dependencies[service] = set(graph[service])
            worklist.extend(dependencies[service] - dependencies.keys())

    pending = set(dependencies)
    result = []
    while pending:
        ready = sorted(s for s in pending if not (dependencies[s] & pending))
        if not ready:
            raise ValueError("cyclic dependency")
        result.append(ready)
        pending.difference_update(ready)
    return result
