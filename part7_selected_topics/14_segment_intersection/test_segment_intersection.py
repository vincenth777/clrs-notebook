import random
from fractions import Fraction as F

from clrs_test_utils import load_solution

segments_intersect = load_solution(__file__, "segment_intersection").segments_intersect


def exact_intersect(A, B, C, D):
    """Independent exact intersection test for non-degenerate segments."""
    rx, ry = B[0] - A[0], B[1] - A[1]
    sx, sy = D[0] - C[0], D[1] - C[1]
    qpx, qpy = C[0] - A[0], C[1] - A[1]
    denom = rx * sy - ry * sx
    if denom != 0:
        t = F(qpx * sy - qpy * sx, denom)
        u = F(qpx * ry - qpy * rx, denom)
        return 0 <= t <= 1 and 0 <= u <= 1
    # parallel
    if qpx * ry - qpy * rx != 0:
        return False  # parallel, not collinear
    rr = rx * rx + ry * ry
    t0 = F(qpx * rx + qpy * ry, rr)
    t1 = t0 + F(sx * rx + sy * ry, rr)
    lo, hi = min(t0, t1), max(t0, t1)
    return lo <= 1 and hi >= 0


def test_known_cases():
    assert segments_intersect((0, 0), (4, 4), (0, 4), (4, 0))  # cross
    assert not segments_intersect((0, 0), (1, 1), (2, 2), (3, 3))  # collinear disjoint
    assert segments_intersect((0, 0), (2, 2), (1, 1), (3, 3))  # collinear overlap
    assert segments_intersect((0, 0), (2, 0), (2, 0), (4, 0))  # touch endpoint
    assert not segments_intersect((0, 0), (1, 0), (0, 1), (1, 1))  # parallel apart
    assert segments_intersect((0, 0), (4, 0), (2, 0), (2, 5))  # T junction


def test_random_non_degenerate():
    rng = random.Random(62)
    for _ in range(3000):
        pts = []
        while len(pts) < 4:
            p = (rng.randint(-4, 4), rng.randint(-4, 4))
            pts.append(p)
        A, B, C, D = pts
        if A == B or C == D:
            continue
        assert segments_intersect(A, B, C, D) == exact_intersect(A, B, C, D)
