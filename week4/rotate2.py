def rotate(lst: list[object]) -> None:
    """
    >>> n1 = [1, 2, 3]
    >>> rotate(n1)
    >>> n1
    [2, 3, 1]
    
    """
    eerste = lst[0]
    for index in range(len(lst) - 1):
        lst[index] = lst[index + 1]
    lst[len(lst) - 1] = eerste
 
        
        
       
        