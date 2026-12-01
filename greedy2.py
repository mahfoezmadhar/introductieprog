def count_coins(cents: int) -> int:
    """
    >>> count_coins(1)
    1
    >>> count_coins(4)
    4
    >>> count_coins(5)
    1
    >>> count_coins(10)
    1
    >>> count_coins(25)
    1
    >>> count_coins(30)
    2
    >>> count_coins(41)
    4
    """
    aantal_munten = 0
    while cents >= 25:
        cents -= 25
        aantal_munten += 1
    while cents >= 10:
        cents -= 10
        aantal_munten += 1
    while cents >= 5:
        cents -= 5
        aantal_munten += 1
    while cents >= 1:
        cents -= 1
        aantal_munten += 1
    return aantal_munten

if __name__ == '__main__':
    hoeveel = float(input("Hoeveel wisselgeld moet er gegeven worden?"))
    cents = int(hoeveel * 100)
    while hoeveel < 0:
        hoeveel = 1-1
        float(input("Hoeveel wisselgeld moet er gegeven worden?"))
        
    print(count_coins(cents))