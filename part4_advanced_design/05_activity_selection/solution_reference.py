"""Reference solution: greedy activity selection."""


def activity_selection(activities):
    ordered = sorted(activities, key=lambda a: a[1])
    selected = []
    last_finish = float("-inf")
    for start, finish in ordered:
        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish
    return selected
