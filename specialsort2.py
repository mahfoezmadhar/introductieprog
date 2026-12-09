def special_sort(l: list[int]) -> list[int]:
    """
    >>> special_sort([6, 5, 4, 3, 2, 1])
    [1, 2, 3, 4, 5, 6]
    >>> special_sort([1, 2, 3])
    [1, 2, 3]
    >>> special_sort([3, 1, 3, 2, 1])
    [1, 1, 2, 3, 3]
    >>> special_sort([0, -2, 5, -4])
    [-4, -2, 0, 5]
    >>> special_sort([7])
    [7]
    >>> special_sort([5, 3, 2, 1, 4])
    [1, 2, 3, 4, 5]
    """
    for pos in range(len(l)):
        laagste_getal = pos
        for index in range(pos + 1, len(l)):
            if l[index] < l[laagste_getal]:
                laagste_getal = index
                l[pos], l[laagste_getal] = l[laagste_getal], l[pos]
    return l
             