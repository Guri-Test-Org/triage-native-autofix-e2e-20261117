def waves(graph, targets):
    pending = set(targets)
    frontier = list(pending)
    while frontier:
        service = frontier.pop()
        for dependency in graph[service]:
            if dependency not in pending:
                pending.add(dependency)
                frontier.append(dependency)

    result = []
    done = set()
    while pending:
        ready = sorted(s for s in pending if not (set(graph[s]) & pending))
        if not ready:
            raise ValueError("cyclic dependency")
        result.append(ready)
        done.update(ready)
        pending.difference_update(ready)
    return result
