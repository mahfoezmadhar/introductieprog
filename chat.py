
# Schrijf vier doctests per functie in de docstring. Vervang pass door je code.


def bus_ride(capacity: int, changes: list[int]) -> list[int]:
    """
    >>> bus_ride(5, [3, 4, -2, 0, 1])
    [3, 5, 3, 3, 4]
    >>> bus_ride(0, [3, 2, 0, 3, 2])
    [0, 0, 0, 0, 0]
    >>> bus_ride(3, [])
    []
    >>> bus_ride(3, [0, 0, 0, 0, 0])
    [0, 0, 0, 0, 0]
    """
    nieuwe_lijst = []
    aantal = 0
    over = 0
    if changes == []:
        return []
    for reizigers in changes:
        aantal += reizigers
        if aantal < capacity:
            nieuwe_lijst.append(aantal)
        else:
            nieuwe_lijst.append(capacity)
            aantal = 5
    return nieuwe_lijst
        


def visible_text(message: str) -> str:
    """
    >>> visible_text('pak#rode#de tas##!')
    'pak de tas!'
    >>> visible_text('')
    ''
    >>> visible_text('hallo####allemaal#!')
    'hallo allemaal'
    >>> visible_text('hallo##hoe##gaat##het')
    'hallo hoe gaat het'
    
    """
    zin = ''
    count = 0
    woord = ''
    i = 0
    zichtbaar = True
    for index in message:
        if index == '#':
            if zichtbaarheid == True and count == 0:
                zin += woord
                woord = ''
            elif zichtbaarheid == True and count != 0:
                zin += ' ' + woord
                woord = ''
            count += 1
            if count % 2 != 0:
                zichtbaar = False
            elif count % 2 == 0:
                zichtbaar = True
            
        if index != '#' and zichtbaar == True:
            woord += index
        

    return zin


def opens_safe(keys: list[int], code: int) -> bool:
    """
    
    """
    pass


def score_history(commands: str) -> list[int]:
    """
    
    """
    pass


def toggle_lamps(n: int, steps: list[int]) -> str:
    """
    
    """
    pass