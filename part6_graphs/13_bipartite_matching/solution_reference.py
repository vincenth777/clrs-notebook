"""Reference solution: Kuhn's augmenting-path bipartite matching."""


def max_bipartite_matching(adj, n_left, n_right):
    match_right = [-1] * n_right  # right vertex -> matched left vertex

    def try_augment(u, seen):
        for v in adj.get(u, []):
            if not seen[v]:
                seen[v] = True
                if match_right[v] == -1 or try_augment(match_right[v], seen):
                    match_right[v] = u
                    return True
        return False

    result = 0
    for u in range(n_left):
        seen = [False] * n_right
        if try_augment(u, seen):
            result += 1
    return result
