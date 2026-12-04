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
    nieuwe_lijstelementen
    for index in lst:
        nieuwe_lijstelementen.append(index)
        teller += 1
        if teller == n:
            nieuwe_lijstelementen.append(index)
            
            teller = 0
    return nieuwe_lijst
    
        
        
        
    