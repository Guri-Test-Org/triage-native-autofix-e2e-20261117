from collections import defaultdict
from heapq import heappop, heappush


def route(edges, start, target):
    """Rank routes by total cost, hop count, then path for nonnegative costs."""
    graph = defaultdict(list)
    for a, b, cost in edges:
        graph[a].append((b, cost))
    initial = (0, 0, (start,))
    queue = [initial]
    best = {start: initial}
    while queue:
        rank = heappop(queue)
        total, hops, path = rank
        vertex = path[-1]
        if rank != best[vertex]:
            continue
        if vertex == target:
            return list(path)
        for nxt, cost in graph[vertex]:
            candidate = (total + cost, hops + 1, path + (nxt,))
            if nxt not in best or candidate < best[nxt]:
                best[nxt] = candidate
                heappush(queue, candidate)
    return None
