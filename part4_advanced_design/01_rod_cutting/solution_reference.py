"""Reference solution: bottom-up rod cutting."""


def cut_rod(prices, n):
    revenue = [0] * (n + 1)
    for length in range(1, n + 1):
        best = float("-inf")
        for first_cut in range(1, length + 1):
            best = max(best, prices[first_cut - 1] + revenue[length - first_cut])
        revenue[length] = best
    return revenue[n]
