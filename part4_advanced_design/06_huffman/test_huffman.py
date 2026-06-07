import heapq
import random

from clrs_test_utils import load_solution

huffman = load_solution(__file__, "huffman").huffman


def optimal_cost(freqs):
    if len(freqs) <= 1:
        return sum(freqs.values())  # 1 bit per symbol when a single symbol
    heap = list(freqs.values())
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        total += a + b
        heapq.heappush(heap, a + b)
    return total


def is_prefix_free(codes):
    items = sorted(codes.values())
    for i in range(len(items) - 1):
        if items[i + 1].startswith(items[i]):
            return False
    return True


def weighted_length(freqs, codes):
    return sum(freqs[s] * len(codes[s]) for s in freqs)


def check(freqs):
    codes = huffman(freqs)
    assert set(codes) == set(freqs)
    if len(freqs) >= 1:
        assert all(len(c) >= 1 for c in codes.values())
    assert is_prefix_free(codes)
    assert weighted_length(freqs, codes) == optimal_cost(freqs)


def test_empty():
    assert huffman({}) == {}


def test_single():
    assert huffman({"a": 5}) == {"a": "0"}


def test_clrs_example():
    check({"a": 45, "b": 13, "c": 12, "d": 16, "e": 9, "f": 5})


def test_random():
    rng = random.Random(22)
    for _ in range(200):
        n = rng.randint(1, 8)
        freqs = {chr(ord("a") + i): rng.randint(1, 50) for i in range(n)}
        check(freqs)
