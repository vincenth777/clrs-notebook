"""Reference solution: Prim's MST with a binary heap."""

import heapq


def prim(n, edges):
    adj = {i: [] for i in range(n)}
    for u, v, w in edges:
        adj[u].append((w, v))
        adj[v].append((w, u))

    visited = [False] * n
    heap = [(0, 0)]
    total = 0
    seen = 0
    while heap and seen < n:
        w, u = heapq.heappop(heap)
        if visited[u]:
            continue
        visited[u] = True
        total += w
        seen += 1
        for nw, v in adj[u]:
            if not visited[v]:
                heapq.heappush(heap, (nw, v))
    return total
