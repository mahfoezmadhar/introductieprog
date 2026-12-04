def compact(lst: list[object]) -> list[object]:
    """
    >>> compact([0, 1, False, 2, '', 3, None])
    [1, 2, 3]
    >>> compact([])
    []
    >>> compact([0, False, '', None, [], {}, (), 0.0])
    []
    >>> compact([1, 2, 3])
    [1, 2, 3]
    >>> compact(['', 'hallo', ' ', '0'])
    ['hallo', ' ', '0']
    >>> compact([-2, 0, -1, 0.0, 2.5])
    [-2, -1, 2.5]
        
    
    """
    
    nieuwe_lijst = []
    for index in lst:
        if index == True:
            nieuwe_lijst.append(index)
    return nieuwe_lijst