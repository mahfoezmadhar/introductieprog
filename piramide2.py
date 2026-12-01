def piramide(hoogte: int) -> none:
    """
    >>> print_piramide(1)
    ##
    >>> print_piramide(2)
     ##
    ###
    """
    helke = 2
    spatie = (hoogte + 1) - 1
    i = 0
    j = 0
    for index in range(hoogte + 1):
        i = 0
        j = 0
        spatie -= 1
        while i <= spatie:
            print(' ', end='')
            i += 1
        while j <= hekje
