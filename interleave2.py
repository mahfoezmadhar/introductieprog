def interleave(lst1: list[object], lst2: list[object], keep: bool) -> list[object]:
    """
    >>> interleave([1, 2, 3], [4, 5, 6], True)
    [1, 4, 2, 5, 3, 6]
    >>> interleave([1, 2, 3], [4, 5, 6], False)
    [1, 4, 2, 5, 3, 6]
    >>> interleave([1, 2, 3, 4], [5, 6], True)
    [1, 5, 2, 6, 3, 4]
    >>> interleave([1, 2, 3, 4], [5, 6], False)
    [1, 5, 2, 6]
    >>> interleave([1, 2], [3, 4, 5, 6], True)
    [1, 3, 2, 4, 5, 6]
    >>> interleave([1, 2], [3, 4, 5, 6], False)
    [1, 3, 2, 4]
    
    """
    i = 0
    j = 0 
    nieuwe_lijst = []
    
    if len(lst1) > len(lst2):
        if keep:
            while i < len(lst2) and j < len(lst2):
                nieuwe_lijst.append(lst1[i])
                nieuwe_lijst.append(lst2[j])
                i += 1 
                j += 1 
            for index in range(len(lst2), len(lst1)):
                nieuwe_lijst.append(lst1[index])
        else:
            for cijfer in range(len(lst2)):
                if lst1[cijfer] not in nieuwe_lijst:
                    nieuwe_lijst.append(lst1[cijfer])
                if lst2[cijfer] not in nieuwe_lijst:
                    nieuwe_lijst.append(lst2[cijfer])
    
    if len(lst1) = len(lst2):
        if keep:
            for index in range(len(lst1)):
                nieuwe_lijst.append(lst1[index])
                nieuwe_lijst.append(lst2[index])
        else:
            for cijfer in range(len(lst2)):
                if lst1[cijfer] not in nieuwe_lijst:
                    nieuwe_lijst.append(lst1[cijfer])
                if lst2[cijfer] not in nieuwe_lijst:
                    nieuwe_lijst.append(lst2[cijfer])
        

    if len(lst1) < len(lst2):
                if keep:
            while i < len(lst2) and j < len(lst2):
                nieuwe_lijst.append(lst1[i])
                nieuwe_lijst.append(lst2[j])
                i += 1 
                j += 1 
            for index in range(len(lst2), len(lst1)):
                nieuwe_lijst.append(lst1[index])
        else:
            for cijfer in range(len(lst2)):
                if lst1[cijfer] not in nieuwe_lijst:
                    nieuwe_lijst.append(lst1[cijfer])
                if lst2[cijfer] not in nieuwe_lijst:
                    nieuwe_lijst.append(lst2[cijfer])
                
            
            
            
    return nieuwe_lijst
            

            
            
            
        
    
    