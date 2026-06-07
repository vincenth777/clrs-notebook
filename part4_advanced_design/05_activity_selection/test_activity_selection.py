import random
from functools import lru_cache

from clrs_test_utils import load_solution

activity_selection = load_solution(__file__, "activity_selection").activity_selection


def max_compatible_count(activities):
    acts = sorted(activities, key=lambda a: a[1])
    n = len(acts)

    @lru_cache(None)
    def best(i, last_finish):
        if i == n:
            return 0
        skip = best(i + 1, last_finish)
        take = 0
        if acts[i][0] >= last_finish:
            take = 1 + best(i + 1, acts[i][1])
        return max(skip, take)

    return best(0, float("-inf"))


def is_conflict_free(selected):
    s = sorted(selected, key=lambda a: a[0])
    for (s1, f1), (s2, f2) in zip(s, s[1:]):
        if s2 < f1:
            return False
    return True


def check(activities):
    result = activity_selection(activities)
    assert all(a in activities for a in result)
    assert is_conflict_free(result)
    assert len(result) == max_compatible_count(activities)


def test_clrs_example():
    acts = [
        (1, 4),
        (3, 5),
        (0, 6),
        (5, 7),
        (3, 9),
        (5, 9),
        (6, 10),
        (8, 11),
        (8, 12),
        (2, 14),
        (12, 16),
    ]
    check(acts)
    assert len(activity_selection(acts)) == 4


def test_empty():
    assert activity_selection([]) == []


def test_random():
    rng = random.Random(21)
    for _ in range(200):
        acts = []
        for _ in range(rng.randint(0, 12)):
            s = rng.randint(0, 20)
            f = s + rng.randint(1, 10)
            acts.append((s, f))
        check(acts)
