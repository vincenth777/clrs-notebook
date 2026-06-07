"""Reference solution: Johnson's algorithm."""

import heapq


def johnson(n, edges):
    INF = float("inf")

    # Bellman-Ford from a virtual source connected to all vertices with weight 0.
    h = [0] * n
    for _ in range(n):  # n iterations (n-1 plus one extra for cycle check)
        changed = False
        for u, v, w in edges:
            if h[u] + w < h[v]:
                h[v] = h[u] + w
                changed = True
        if not changed:
            break
    else:
        # Did not converge within n iterations -> negative cycle.
        for u, v, w in edges:
            if h[u] + w < h[v]:
                return None

    # Reweight edges.
    adj = {i: [] for i in range(n)}
    for u, v, w in edges:
        adj[u].append((v, w + h[u] - h[v]))

    matrix = []
    for s in range(n):
        dist = [INF] * n
        dist[s] = 0
        heap = [(0, s)]
        while heap:
            d, u = heapq.heappop(heap)
            if d > dist[u]:
                continue
            for v, w in adj[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(heap, (d + w, v))
        # Undo reweighting.
        row = [dist[v] - h[s] + h[v] if dist[v] != INF else INF for v in range(n)]
        matrix.append(row)
    return matrix
