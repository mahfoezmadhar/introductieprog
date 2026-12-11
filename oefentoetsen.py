def select_not_lower(strs: list[str]) -> list[object]:
    """
    >>> select_not_lower(['Roep', 'maar', 'HALLO'])
    [['Roep', 'HALLO'], 1]
    >>> select_not_lower([])
    [[], 0]
    
    """
    
    gekozen = []
    aantal overgeslagen = 0
    for woord in strs:
        for letters in woord: