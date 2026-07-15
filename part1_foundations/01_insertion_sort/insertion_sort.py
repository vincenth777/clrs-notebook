"""Insertion sort (CLRS Ch. 2).

Implement the function below, then run:  ./study.py test insertion_sort
"""


def insertion_sort(a):
    """Sort list ``a`` ascending in place and return it."""
    for j in range(1, len(a)):
        key = a[j] #the value to be inserted. save it in temp variable since this will be overwritten
        i = j - 1
        while i >= 0 and a[i] > key:
            a[i + 1] = a[i] #shifts the bigger item to the right
            i -= 1
        a[i + 1] = key
    return a
