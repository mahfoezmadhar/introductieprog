def uniq(lst: list[object]) -> list[object]:
    """
    >>> uniq([1, 3, 4, 3, 'a', 'a'])
    [1, 3, 4, 'a']
    >>> uniq([])
    []
    >>> uniq(['a', 'b', 'c', ])
    
    
    """
    
    teller = 0
    nieuwe_lijst = []
    for index in lst:
        if index not in nieuwe_lijst:
            nieuwe_lijst.append(index)
    return nieuwe_lijst
        
    