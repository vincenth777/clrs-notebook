"""Reference solution: full DFS with timestamps (iterative)."""


def dfs(graph):
    disc = {}
    fin = {}
    time = 0
    for start in sorted(graph):
        if start in disc:
            continue
        time += 1
        disc[start] = time
        # stack of (vertex, iterator over neighbors)
        stack = [(start, iter(graph[start]))]
        while stack:
            u, it = stack[-1]
            advanced = False
            for v in it:
                if v not in disc:
                    time += 1
                    disc[v] = time
                    stack.append((v, iter(graph[v])))
                    advanced = True
                    break
            if not advanced:
                time += 1
                fin[u] = time
                stack.pop()
    return {u: (disc[u], fin[u]) for u in graph}
