"""Reference solution: DAG shortest paths via topological order."""

from collections import deque


def _topo_order(graph):
    indeg = {u: 0 for u in graph}
    for u in graph:
        for v, _ in graph[u]:
            indeg[v] += 1
    q = deque(u for u in graph if indeg[u] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v, _ in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order


def dag_shortest_paths(graph, source):
    dist = {v: float("inf") for v in graph}
    dist[source] = 0
    for u in _topo_order(graph):
        if dist[u] == float("inf"):
            continue
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    return dist
