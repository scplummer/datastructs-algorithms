from dsa.sorting.sorting import merge_sort


def test_merge_sort():
    A = [3, 7, 4, 2, 1, 5]
    assert merge_sort(A, 0, len(A)) == A.sort()