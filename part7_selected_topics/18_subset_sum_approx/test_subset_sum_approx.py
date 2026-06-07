import random

from clrs_test_utils import load_solution

approx_subset_sum = load_solution(__file__, "subset_sum_approx").approx_subset_sum


def exact_best(nums, target):
    reachable = {0}
    for x in nums:
        reachable |= {y + x for y in reachable if y + x <= target}
    return max(reachable)


def test_clrs_example():
    nums = [104, 102, 201, 101]
    target = 308
    eps = 0.40
    opt = exact_best(nums, target)
    z = approx_subset_sum(nums, target, eps)
    assert z <= target
    assert z >= (1 - eps) * opt


def test_within_ratio():
    rng = random.Random(66)
    for _ in range(300):
        n = rng.randint(1, 12)
        nums = [rng.randint(1, 200) for _ in range(n)]
        target = rng.randint(1, sum(nums))
        eps = rng.choice([0.1, 0.25, 0.5])
        opt = exact_best(nums, target)
        z = approx_subset_sum(nums, target, eps)
        assert z <= target
        assert z >= (1 - eps) * opt - 1e-9
