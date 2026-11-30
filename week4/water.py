def hoeveelheid_water(minuten: int) -> int:
    """
    >>> hoeveelheid_water(1)
    12
    >>> hoeveelheid_water(2)
    24
    """
    return minuten * 12

if __name__ == '__main__':
    minuten = int(input("Hoeveel minuten douche je?"))
    print(hoeveelheid_water(minuten))