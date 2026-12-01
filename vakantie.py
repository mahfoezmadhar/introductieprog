def travel_costs(km: int) -> float:
    """
    >>> travel_costs(1250)
    325
    >>> travel_costs(800)
    208
    
    """
    reiskosten = 0.13 * 2 * km
    return reiskosten

def overnight_costs(nights: int) -> float:
    """
    >>> overnight_costs(2)
    120
    >>> overnight_costs(0)
    0
    >>> overnight_costs(10)
    60

    """
    return nights * 60

def total_costs(km: int, nights: int) -> int:
    """
    Bepaalt de totale kosten op basis van de afstand en het aantal
    nachten en rondt af naar hele euro's.
    Deze functie delegeert zoveel mogelijk werk naar de andere
    twee functies (roep die dus hier aan).
    """

if __name__ == '__main__':
    <Schrijf hier code die input van de gebruiker opvraagt,
    total_costs aanroept, en print hoeveel de vakantie gaat kosten>