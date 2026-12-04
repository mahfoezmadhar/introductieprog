def chunk(lst: list[int], n: int) -> list[int]:
    """
    >>> chunk([1, 2, 3, 4, 5, 6], 2)
    [[1, 2], [3, 4], [5, 6]]
    >>> chunk([1, 2, 3, 4, 5], 2)
    [[1, 2], [3, 4], [5]]
    >>> chunk([1, 2, 3, 4, 5], 3)
    [[1, 2, 3], [4, 5]]
    
    """
    teller = 0
    nieuwe_lijst = []
    nieuwe_lijsten = []
    for index in lst:
        nieuwe_lijst.append(index)
        teller += 1
        if teller == n:
            nieuwe_lijsten.append(nieuwe_lijst)
            teller = 0
            nieuwe_lijst = []
    
    nieuwe_lijsten.append(nieuwe_lijst)
            
    return nieuwe_lijsten
    
        
        
        
    