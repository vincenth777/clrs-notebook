"""Reference solution: Edmonds-Karp maximum flow."""

from collections import defaultdict, deque


def max_flow(n, edges, source, sink):
    cap = defaultdict(lambda: defaultdict(int))
    for u, v, c in edges:
        cap[u][v] += c
        cap[v][u] += 0  # ensure reverse edge exists in residual graph

    if source == sink:
        return 0

    total = 0
    while True:
        # BFS for an augmenting path in the residual network.
        parent = {source: None}
        q = deque([source])
        while q:
            u = q.popleft()
            if u == sink:
                break
            for v, residual in cap[u].items():
                if residual > 0 and v not in parent:
                    parent[v] = u
                    q.append(v)
        if sink not in parent:
            break

        # Bottleneck along the path.
        bottleneck = float("inf")
        v = sink
        while parent[v] is not None:
            u = parent[v]
            bottleneck = min(bottleneck, cap[u][v])
            v = u

        # Update residual capacities.
        v = sink
        while parent[v] is not None:
            u = parent[v]
            cap[u][v] -= bottleneck
            cap[v][u] += bottleneck
            v = u

        total += bottleneck
    return total
