def travel_costs(km: int) -> float:
    """
    >>> travel_costs(1250)
    325
    >>> travel_costs(800)
    208
    
    """
    reiskosten = 0.13 * 2 * km
    return round(reiskosten)

def overnight_costs(nights: int) -> float:
    """
    >>> overnight_costs(2)
    120
    >>> overnight_costs(0)
    0
    >>> overnight_costs(10)
    60

    """
    return roundnights * 60

def total_costs(km: int, nights: int) -> int:
    """
    >>> total_costs(1250, 5)
    625
    >>> total_costs(800, 10)
    808
    >>> total_costs(2159, 12)
    1281

    """
    return travel_costs(km) + overnight_costs(nights)

if __name__ == '__main__':
    km = int(input("Hoe ver ga je weg in kilometers?"))
    nights = int(input("Hoe veel nachten is je verblijf?"))
    total_costs = round(travel_costs(km) + overnight_costs(nights))
    print(f"Jouw vakantie kost: {total_costs}")