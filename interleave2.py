def interleave(lst1: list[object], lst2: list[object], keep: bool) -> list[object]:
    """
    >>> interleave([1, 2, 3], [4, 5, 6], True)
    [1, 4, 2, 5, 3, 6]
    >>> interleave([1, 2, 3], [4, 5, 6], False)
    [1, 4, 2, 5, 3, 6]
    >>> interleave([1, 2, 3, 4], [5, 6], True)
    [1, 5, 2, 6, 3, 4]
    >>> interleave([1, 2, 3, 4], [5, 6], False)
    [1, 5, 2, 6]
    >>> interleave([1, 2], [3, 4, 5, 6], True)
    [1, 3, 2, 4, 5, 6]
    >>> interleave([1, 2], [3, 4, 5, 6], False)
    [1, 3, 2, 4]
    
    """
    i = 0
    j = 0 
    nieuwe_lijst = []
    while i > len(lst1) and j > len(lst2):
        if keep == True:
            nieuwe_lijst.append(lst1[i])
            nieuwe_lijst.append(lst2[j])
            i += 1 
            j += 1 
        else:
            if lst1[i] not in nieuwe_lijst:
                nieuwe_lijst.append(lst1[i])
            elif lst2[i] not in nieuwe_lijst:
                nieuwe_lijst.append(lst2[j])
            i += 1 
            j += 1 
    return nieuwe_lijst
            
            
            
        
    
    