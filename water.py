def hoeveelheid_water(minuten: int) -> int:
    """
    >>> hoeveelheid_water(1)
    12
    >>> hoeveelheid_water(2)
    24
    """
    return minuut * 12

if __name__ == '__main__':
    minut = int(input("Hoeveel minuten douche je?"))
    print(hoeveelheid_water(minuut))