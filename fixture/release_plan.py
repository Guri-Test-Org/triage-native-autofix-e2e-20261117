def waves(graph, targets):
    worklist = set(targets)
    dependencies = {}
    while worklist:
        service = worklist.pop()
        dependencies[service] = set(graph[service])
        worklist.update(dependencies[service].difference(dependencies))

    pending = set(dependencies)
    result = []
    while pending:
        ready = sorted(s for s in pending if not (dependencies[s] & pending))
        if not ready:
            raise ValueError("cyclic dependency")
        result.append(ready)
        pending.difference_update(ready)
    return result
