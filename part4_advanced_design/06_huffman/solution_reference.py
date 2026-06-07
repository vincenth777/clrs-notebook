"""Reference solution: Huffman coding."""

import heapq
import itertools


def huffman(freqs):
    if not freqs:
        return {}
    if len(freqs) == 1:
        (sym,) = freqs
        return {sym: "0"}

    counter = itertools.count()
    # heap entries: (weight, tie_breaker, node) where node is symbol or (left, right)
    heap = [(w, next(counter), s) for s, w in freqs.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        w1, _, n1 = heapq.heappop(heap)
        w2, _, n2 = heapq.heappop(heap)
        heapq.heappush(heap, (w1 + w2, next(counter), (n1, n2)))

    _, _, root = heap[0]

    codes = {}

    def walk(node, prefix):
        if isinstance(node, tuple):
            walk(node[0], prefix + "0")
            walk(node[1], prefix + "1")
        else:
            codes[node] = prefix

    walk(root, "")
    return codes
