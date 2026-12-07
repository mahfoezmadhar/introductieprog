def contig(lst: list[int]) -> list[list[int]]:
    
    """
    >>> contig([1, 2, 3, 5, 6, 9])
    [[1, 2, 3], [5, 6], [9]]
    >>> contig([1, 2, 3])
    [[1, 2, 3]]
    >>> contig([1, 3, 5])
    [[1], [3], [5]]
    >>> contig([])
    []
    """
    nieuwe_lijst = []
    tijdelijk = []
    
    if lst != []:
        tijdelijk.append(lst[0])
    else:
        return []
    
    for index in range(len(lst)):
        if index != 0:
            if lst[index] - lst[index - 1] == 1:
                tijdelijk.append(lst[index])
            elif lst[index] - lst[index - 1] != 1:
                nieuwe_lijst.append(tijdelijk)
                tijdelijk = []
                tijdelijk.append(lst[index])
    nieuwe_lijst.append(tijdelijk)
    return nieuwe_lijst