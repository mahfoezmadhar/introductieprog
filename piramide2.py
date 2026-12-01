def piramide(hoogte: int) -> none:
    """
    >>> print_piramide(1)
    ##
    >>> print_piramide(2)
     ##
    ###
    """
    helke = 1
    spatie = hoogte
    for index in range(hoogte + 1):
        i = 0
        j = 0
        spatie -= 1
        hekje += 1
        while i <= spatie:
            print(' ', end='')
            i += 1
        while j <= hekje:
            print('#', end='')
            j += 1
    return ()








if __name__ == '__main__':
    aantal = int(input("Hoe hoog moet de piramide zijn? "))

    while aantal <= 0 or aantal > 23:
        aantal = int(input("Hoe hoog moet de piramide zijn? "))

    print_piramide(aantal)