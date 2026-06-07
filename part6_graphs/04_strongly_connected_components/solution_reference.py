"""Reference solution: Kosaraju's SCC algorithm (iterative)."""


def strongly_connected_components(graph):
    # Pass 1: order vertices by finish time on G.
    visited = set()
    order = []
    for start in graph:
        if start in visited:
            continue
        stack = [(start, iter(graph[start]))]
        visited.add(start)
        while stack:
            u, it = stack[-1]
            advanced = False
            for v in it:
                if v not in visited:
                    visited.add(v)
                    stack.append((v, iter(graph[v])))
                    advanced = True
                    break
            if not advanced:
                order.append(u)
                stack.pop()

    # Build transpose.
    transpose = {u: [] for u in graph}
    for u in graph:
        for v in graph[u]:
            transpose[v].append(u)

    # Pass 2: DFS transpose in reverse finish order.
    visited = set()
    components = []
    for start in reversed(order):
        if start in visited:
            continue
        comp = []
        stack = [start]
        visited.add(start)
        while stack:
            u = stack.pop()
            comp.append(u)
            for v in transpose[u]:
                if v not in visited:
                    visited.add(v)
                    stack.append(v)
        components.append(frozenset(comp))
    return components
