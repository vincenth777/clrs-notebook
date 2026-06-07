"""Reference solution: heapsort with an array-backed max-heap."""


def _max_heapify(a, i, heap_size):
    while True:
        left = 2 * i + 1
        right = 2 * i + 2
        largest = i
        if left < heap_size and a[left] > a[largest]:
            largest = left
        if right < heap_size and a[right] > a[largest]:
            largest = right
        if largest == i:
            return
        a[i], a[largest] = a[largest], a[i]
        i = largest


def _build_max_heap(a):
    for i in range(len(a) // 2 - 1, -1, -1):
        _max_heapify(a, i, len(a))


def heapsort(a):
    _build_max_heap(a)
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _max_heapify(a, 0, end)
    return a
