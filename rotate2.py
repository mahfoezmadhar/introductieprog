def rotate(lst: list[object]) -> None:
    """
    >>> n1 = [1, 2, 3]
    >>> rotate(n1)
    >>> n1
    [2, 3, 1]
    
    """
    
    for index in range(1, len(lst) - 1):
        if index != -1:
            lst[index] = lst[index + 1]
        else:
            lst[index] = lst[0]
            lst[0] = lst[index]
    
       
        