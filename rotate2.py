def rotate(lst: list[object]) -> None:
    """
    >>> n1 = [1, 2, 3]
    >>> rotate(n1)
    >>> n1
    [2, 3, 1]
    
    """
    
    for index in range(len(lst)):
        if index != 0
            lst[index - 1] = lst[index]
        else:
                    if index == 0:
            lst[len(lst) - 1] = lst[0]
        
        