def calculate_cafeine(coffee: int, tea: int, energy: int, cola: int) -> int:
    """
    >>> calculate_cafeine(2, 1, 0, 0)
    225
    >>> calculate_cafeine(2, 0, 2, 0)
    340
    >>> calculate_cafeine(0, 0, 0, 1)
    450
    """
    cafeine = coffee * 90 + tea * 45 + energy * 80 + cola * 40
    return cafeine

if __name__ == '__main__':
    coffee = int(input("Hoeveel koppen koffie?"))
    tea = int(input("Hoeveel koppen thee?"))
    energy = int(input("Hoeveel energiedrankjes?"))
    cola = int(input("Hoeveel glazen cola?"))
    cafeine = calculate_cafeine(coffee, tea, energy, cola)
    cafeine = coffee * 90 + tea * 45 + energy * 80 + cola * 40
    print (f"Je krijgt {calculate_cafeine(coffee, tea, energy, cola)} 
    mg cafeïne binnen.")
