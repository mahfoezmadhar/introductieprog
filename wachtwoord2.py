def check_length(password: str) -> bool:
    """
    >>> check_password('haiekslogvdvfdfrfre')
    True
    >>> check_password('hallodfgrfggrrgrggr')
    False
    >>> check_password('')
    False
    """
    if len(password) >= 8:
        return True
    return False
    

def check_letter(password: str) -> bool:
    """
    >>> check_letter('Hallo')
    True
    >>> check_letter('geodemorgen')
    False
    >>> check_letter('Hoi')
    True
    """
    teller1 = 0
    teller2 = 0
    for index in password:
        if index.isupper():
            teller1 += 1 
        if index.islower():
            teller2 += 1
        if teller1 > 0 and teller2 > 0:
            return True
    return False

def check_number(password: str) -> bool:
    """
    >>> check_number('hallo1')
    True
    >>> check_number('hallo')
    False
    >>> check_number('mahfoez08')
    True
    """
    for index in password:
        if index.isdigit():
            return True
    return False

def check_password(password: str) -> bool:
    """
    >>> check_password('Mahfoez08')
    True
    >>> check_password('Hdhfheihei82')
    True
    >>> check_password('nee')
    False
    """
    if(
    check_length(password) == True and check_letter(password) == True
    and check_number(password) == True):
        return True
    else:
        return False

if __name__ == '__main__':
    input("Geef een wachtwoord: ")
    if check_password(password) == True:
        print("Het gegeven wachtwoord is valide.")
    else:
        print("Het gegeven wachtwoord is niet valide.")