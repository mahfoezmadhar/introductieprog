def piramide(hoogte: int) -> none:
    """
    >>> piramide(1)
    ##
    >>> piramide(2)
     ##
    ###
    >>> piramide(3)
      ##
     ###
    ####
    """
    hekje = 1
    spatie = hoogte - 2
    for index in range(hoogte):
        i = 0
        j = 0
        while i <= spatie:
            print(' ', end='')
            i += 1
        while j <= hekje:
            print('#', end='')
            j += 1
        print()
        spatie -= 1
        hekje += 1








if __name__ == '__main__':
    hoogte = int(input("Hoe hoog moet de piramide zijn? "))

    while hoogte <= 0 or hoogte > 23:
        hoogte = int(input("Hoe hoog moet de piramide zijn? "))

    piramide(hoogte)