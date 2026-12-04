def chunk(lst: list[int], n: int) -> list[list[int]]:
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
    for index in range(len(lst)):
        nieuwe_lijst.append(lst[index])
        teller += 1
        if teller == n or index == len(lst) - 1:
            nieuwe_lijsten.append(nieuwe_lijst)
            teller = 0
            nieuwe_lijst = []
            
    return nieuwe_lijsten
    
        
        
        
    