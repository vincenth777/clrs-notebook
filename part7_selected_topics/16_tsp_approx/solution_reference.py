"""Reference solution: 2-approximate metric TSP via MST preorder."""


def approx_tsp_tour(n, dist):
    if n == 0:
        return []
    # Prim's MST (adjacency via distance matrix).
    in_tree = [False] * n
    parent = [-1] * n
    key = [float("inf")] * n
    key[0] = 0
    for _ in range(n):
        u = min((k for k in range(n) if not in_tree[k]), key=lambda x: key[x])
        in_tree[u] = True
        for v in range(n):
            if not in_tree[v] and dist[u][v] < key[v]:
                key[v] = dist[u][v]
                parent[v] = u

    children = {i: [] for i in range(n)}
    for v in range(1, n):
        children[parent[v]].append(v)

    order = []
    stack = [0]
    while stack:
        u = stack.pop()
        order.append(u)
        # push children in reverse so smaller indices are visited first
        for c in sorted(children[u], reverse=True):
            stack.append(c)
    return order
