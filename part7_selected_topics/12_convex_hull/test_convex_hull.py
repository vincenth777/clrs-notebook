import random

from clrs_test_utils import load_solution

convex_hull = load_solution(__file__, "convex_hull").convex_hull


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def test_square_ignores_interior():
    pts = [(0, 0), (4, 0), (4, 4), (0, 4), (2, 2), (1, 1)]
    hull = convex_hull(pts)
    assert set(hull) == {(0, 0), (4, 0), (4, 4), (0, 4)}
    assert len(hull) == 4


def test_excludes_collinear_edge_points():
    pts = [(0, 0), (1, 0), (2, 0), (2, 2), (0, 2)]
    hull = convex_hull(pts)
    assert set(hull) == {(0, 0), (2, 0), (2, 2), (0, 2)}


def validate_hull(points, hull):
    pset = set(points)
    assert all(p in pset for p in hull)
    assert len(hull) == len(set(hull))
    if len(hull) < 3:
        return
    n = len(hull)
    # strictly convex, counterclockwise
    for i in range(n):
        o, a, b = hull[i], hull[(i + 1) % n], hull[(i + 2) % n]
        assert cross(o, a, b) > 0
    # every input point inside or on the hull
    for p in points:
        for i in range(n):
            a, b = hull[i], hull[(i + 1) % n]
            assert cross(a, b, p) >= 0


def test_random():
    rng = random.Random(60)
    for _ in range(300):
        n = rng.randint(3, 30)
        points = [(rng.randint(0, 50), rng.randint(0, 50)) for _ in range(n)]
        hull = convex_hull(points)
        validate_hull(points, hull)
