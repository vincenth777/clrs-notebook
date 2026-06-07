"""Reference solution: greedy set cover."""


def greedy_set_cover(universe, subsets):
    uncovered = set(universe)
    chosen = []
    available = [set(s) for s in subsets]
    while uncovered:
        best_idx = -1
        best_gain = -1
        for i, s in enumerate(available):
            gain = len(s & uncovered)
            if gain > best_gain:
                best_gain = gain
                best_idx = i
        if best_gain <= 0:
            raise ValueError("subsets do not cover the universe")
        chosen.append(best_idx)
        uncovered -= available[best_idx]
    return chosen
