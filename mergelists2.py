def merge_lists(lst1: list[int], lst2: list[int]) -> list[int]:
    """
    >>> merge_lists([1, 2, 5], [4, 5, 6])
    [1, 2, 4, 5, 5, 6]
    >>> merge_lists([2], [1, 4, 7])
    [1, 2, 4, 7]
    >>> merge_lists([-5, -1, 3], [-3, 0, 2])
    [-5, -3, -1, 0, 2, 3]
    >>> merge_lists([2, 2], [2, 2])
    [2, 2, 2, 2]
    >>> merge_lists([], [1, 2])
    [1, 2]
    >>> merge_lists([1, 2], [])
    [1, 2]
    """
    nieuwe_lijst = []
    i = 0
    j = 0
    if len(lst1) <= len(lst2):
        while i < len(lst1) and j < len(lst1):
            if lst1[i] >= lst2[j]:
                nieuwe_lijst.append(lst2[j])
                j += 1
            elif lst1[i] < lst2[j]:
                nieuwe_lijst.append(lst1[i])
                i += 1

        if lst1 < lst2:
            for index in range(len(lst1), len(lst2)):
                nieuwe_lijst.append(lst2[index])
        while i < len(lst1):
            nieuwe_lijst.append(lst1[i])
            i += 1 
        while j < len(lst1):
            nieuwe_lijst.append(lst2[j])
            j += 1
                
                
    elif len(lst1) > len(lst2):
        while i < len(lst2) and j < len(lst2):
            if lst1[i] >= lst2[j]:
                nieuwe_lijst.append(lst2[j])
                j += 1
            elif lst1[i] < lst2[j]:
                nieuwe_lijst.append(lst1[i])
                i += 1
        if lst1 > lst2:
            for index in range(len(lst2), len(lst1)):
                nieuwe_lijst.append(lst1[index])
                
        while i < len(lst1):
            nieuwe_lijst.append(lst1[i])
            i += 1 
        while j < len(lst2):
            nieuwe_lijst.append(lst2[j])
            j += 1
                
    return nieuwe_lijst
        
        
    