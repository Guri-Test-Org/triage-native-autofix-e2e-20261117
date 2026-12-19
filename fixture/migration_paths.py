from collections import defaultdict
from heapq import heappop, heappush


def route(edges, start, target):
    graph = defaultdict(list)
    for a, b, cost in edges:
        graph[a].append((b, cost))
    initial = (0, 0, (start,))
    queue = [initial]
    best = {start: initial}
    while queue:
        rank = heappop(queue)
        total, hops, path = rank
        node = path[-1]
        if rank != best[node]:
            continue
        if node == target:
            return list(path)
        for nxt, cost in graph[node]:
            candidate = (total + cost, hops + 1, path + (nxt,))
            if nxt in best and candidate >= best[nxt]:
                continue
            best[nxt] = candidate
            heappush(queue, candidate)
    return None
