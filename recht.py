def is_same_rectangle(ax_length: int, ay_length: int, bx_length: int, by_length: int) -> bool:
    """
    >>> is_same_rectangle(7, 4, 7, 4)
    True
    >>> is_same_rectangle(5, 5, 5, 5)
    True
    >>> is_same_rectangle(7, 4, 8, 4)
    False
    >>> is_same_rectangle(7, 4, 7, 5)
    False
    >>> is_same_rectangle(7, 4, 3, 6)
    False
    """
    if ax_length == bx_length and ay_length == by_length:
        return True
    else:
        return False

def is_same_square(ax_length: int, ay_length: int, bx_length: int, by_length: int) -> bool:
    """
    >>> is_same_square(4, 4, 4, 4)
    True
    >>> is_same_square(1, 1, 1, 1)
    True
    >>> is_same_square(7, 7, 7, 7)
    True
    >>> is_same_square(7, 8, 7, 4)
    False
    >>> is_same_square(4, 4, 4, 5)
    False
    """
    if(
    ax_length == bx_length and ay_length == by_length 
    and (ax_length == ay_length and bx_length == by_length)
    ):
        return True
    else:
        return False

def calculate_length(c1: int, c2: int) -> int:
    """
    >>> calculate_length(0, 7)
    7
    >>> calculate_length(7, 0)
    7
    >>> calculate_length(-3, 4)
    7
    >>> calculate_length(-8, -3)
    5
    """
    return abs(c2 - c1)

if __name__ == '__main__':
    x1a = int(input("Geef de x1 van A:"))
    x2a = int(input("Geef de x2 van A:"))
    y1a = int(input("Geef de y1 van A:"))
    y2a = int(input("Geef de y2 van A:"))
    x1b = int(input("Geef de x1 van B:"))
    x2b = int(input("Geef de x2 van B:"))
    y1b = int(input("Geef de y1 van B:"))
    y2b = int(input("Geef de y2 van B:"))
    ax_length = abs(x2a - x1a)
    ay_length = abs(y2a - y1a)
    bx_length = abs(x2b - x1b)
    by_length = abs(y2b - y1b)
    if is_same_square(ax_length, ay_length, bx_length, by_length) == True:
        print("De rechthoeken zijn gelijk!")
        print("En ze zijn ook nog vierkant!")
        if is_same_rectangle(ax_length, ay_length, bx_length, by_length) == True:
        print("De rechthoeken zijn gelijk!")
    else:
        print("Er is niks aan :(")
        
    
    