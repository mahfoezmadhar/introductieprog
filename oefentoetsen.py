def select_not_lower(strs: list[str]) -> list[object]:
    """
    >>> select_not_lower(['Roep', 'maar', 'HALLO'])
    [['Roep', 'HALLO'], 1]
    >>> select_not_lower([])
    [[], 0]
    >>> select_not_lower(['Raap', 'hallo', 'HALLO'])
    [['Raap', 'HALLO'], 1]
    >>> select_not_lower(['hallo', 'woord', 'niks'])
    [[], 3]
    
    """
    gekozen = []
    overgeslagen = 0
    for woord in strs:
        if not woord.islower():
            gekozen.append(woord)
        else:
            overgeslagen += 1
            
    return [gekozen, overgeslagen]
    
    
    
def zip_strings(strs: list[str]) -> str:
    """
    >>> zip_strings([])
    """
    