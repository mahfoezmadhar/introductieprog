def check_length(password: str) -> bool:
    """
    >>> check_password('haiekslog')
    True
    >>> check_password('hallo')
    False
    >>> check_password('')
    False
    """
    if len(password) >= 8:
        return True
    else:
        return False
    

def check_letter(password: str) -> bool:
    """
    Controleer of het wachtwoord zowel een grote als een
    kleine letter bevat.
    Gebruik een loop om door password te lopen.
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
    Controleer of het wachtwoord een cijfer bevat.
    Gebruik een loop om door password te lopen.
    """
    for index in password:
        if index.isdigit:
            return True
    return False

def check_password(password: str) -> bool:
    """
    Controleer of aan alledrie de eisen is voldaan.
    """

if __name__ == '__main__':
    <Hoofdprogramma mag maar één functie aanroepen>