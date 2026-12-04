def rotate(lst: list[object]) -> None:
    """
    >>> n1 = [1, 2, 3]
    >>> rotate(n1)
    >>> n1
    [2, 3, 1]
    
    """
    lst.append(lst[0])
    for index in range(len(lst)):
        lst[index] = lst[index + 1]
    del lst[-1]
        
        
       
        