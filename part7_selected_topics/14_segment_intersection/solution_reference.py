"""Reference solution: orientation-based segment intersection (CLRS)."""


def _direction(pi, pj, pk):
    return (pk[0] - pi[0]) * (pj[1] - pi[1]) - (pk[1] - pi[1]) * (pj[0] - pi[0])


def _on_segment(pi, pj, pk):
    return min(pi[0], pj[0]) <= pk[0] <= max(pi[0], pj[0]) and min(
        pi[1], pj[1]
    ) <= pk[1] <= max(pi[1], pj[1])


def segments_intersect(p1, p2, p3, p4):
    d1 = _direction(p3, p4, p1)
    d2 = _direction(p3, p4, p2)
    d3 = _direction(p1, p2, p3)
    d4 = _direction(p1, p2, p4)

    if ((d1 > 0 > d2) or (d1 < 0 < d2)) and ((d3 > 0 > d4) or (d3 < 0 < d4)):
        return True
    if d1 == 0 and _on_segment(p3, p4, p1):
        return True
    if d2 == 0 and _on_segment(p3, p4, p2):
        return True
    if d3 == 0 and _on_segment(p1, p2, p3):
        return True
    if d4 == 0 and _on_segment(p1, p2, p4):
        return True
    return False
