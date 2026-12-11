def select_not_lower(strs: list[str]) -> list[object]:
    """
    >>> select_not_lower(['Roep', 'maar', 'HALLO'])
    [['Roep', 'HALLO'], 1]
    >>> select_not_lower([])
    [[], 0]
    >>> select_not_lower(['Raap', 'Maar', 'HALLO'])
    [['Raap', 'Maar', 'HALLO'], 0]
    
    """
    nieuwe_lijst = []
    gekozen = []
    overgeslagen = 0
    hoofd = 0
    for woord in strs:
        for letter in woord:
            if letter.islower() == False:
                hoofd += 1
        if hoofd >= 1:
            gekozen.append(woord)
        else:
            overgeslagen += 1
    return nieuwe