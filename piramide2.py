def piramide(hoogte: int) -> none:
    """
    >>> piramide(1)
    ##
    >>> piramide(2)
     ##
    ###
    """
    hekje = 1
    spatie = hoogte
    for index in range(hoogte + 1):
        i = 0
        j = 0
        spatie -= 1
        hekje += 1
        while i <= spatie:
            print(' ', end='')
            i += 1
            print()
        while j <= hekje:
            print('#', end='')
            j += 1
            print()
    return ()








if __name__ == '__main__':
    aantal = int(input("Hoe hoog moet de piramide zijn? "))

    while aantal <= 0 or aantal > 23:
        aantal = int(input("Hoe hoog moet de piramide zijn? "))

    print_piramide(aantal)