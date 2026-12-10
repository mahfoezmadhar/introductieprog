def interleave(lst1: list[object], lst2: list[object], keep: bool) -> list[object]:
    """
    >>> interleave([1, 2, 3], [4, 5, 6], True)
    [1, 4, 2, 5, 3, 6]
    >>> interleave([1, 2, 3], [4, 5, 6], False)
    [1, 4, 2, 5, 3, 6]
    >>> interleave([0, 1], [0, 1], False)
    [0, 0, 1, 1]
    >>> interleave([1, 2, 3, 4], [5, 6], False)
    [1, 5, 2, 6]
    >>> interleave([1, 2], [3, 4, 5, 6], True)
    [1, 3, 2, 4, 5, 6]
    >>> interleave([1, 2], [3, 4, 5, 6], False)
    [1, 3, 2, 4]
    
    """
    nieuwe_lijst = []
    i = 0
    j = 0
    while i < len(lst1) and j < len(lst2):
        nieuwe_lijst.append(lst1[i])
        nieuwe_lijst.append(lst2[j])
        i += 1 
        j += 1
        if keep:
            for index in range(len(lst2), len(lst1)):
                nieuwe_lijst.append(lst1[index])
            for index in range(len(lst1), len(lst2)):
                nieuwe_lijst.append(lst2[index])
    return nieuwe_lijst