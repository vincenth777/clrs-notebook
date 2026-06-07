"""Reference solution: divide-and-conquer closest pair."""

import math


def closest_pair(points):
    if len(points) < 2:
        raise ValueError("need at least two points")

    px = sorted(points)
    py = sorted(points, key=lambda p: p[1])

    def dist(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def rec(px, py):
        n = len(px)
        if n <= 3:
            best = float("inf")
            for i in range(n):
                for j in range(i + 1, n):
                    best = min(best, dist(px[i], px[j]))
            return best

        mid = n // 2
        mid_x = px[mid][0]
        left_set = set(id(p) for p in px[:mid])

        lx, rx = px[:mid], px[mid:]
        ly = [p for p in py if id(p) in left_set]
        ry = [p for p in py if id(p) not in left_set]

        d = min(rec(lx, ly), rec(rx, ry))

        strip = [p for p in py if abs(p[0] - mid_x) < d]
        for i in range(len(strip)):
            for j in range(i + 1, min(i + 8, len(strip))):
                d = min(d, dist(strip[i], strip[j]))
        return d

    return rec(px, py)
