def chunk(lst: list[int], n: int) -> list[int]:
    """
    
    
    """
    teller = 0
    nieuwe_lijst = []
    for index in lst:
        nieuwe_lijst.append(index)
        teller += 1
    if teller > n:
        lst.append(nieuwe_lijst)
        teller = 0
        
        
        
        
    