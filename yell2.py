def yell(tekst: str) -> str:
    """
    >>> yell('Can't shake it off of me!')
    'Can't shake it off of me!!'
    >>> yell('Who the hell put the muffins the freezer?')
    'Who the hell put the muffins the freezer??'
    >>> yell('Cringe? CRINGE!')
    'Cringe?? CRINGE!!'

    """
    nieuwe_zin = ""
    for index in tekst:
        if index not in "?!":
            nieuwe_zin += index
        else:
            nieuwe_zin += 2 * index
    return nieuwe_zin
    
    
    
    
    
if __name__ == '__main__':
    tekst = input("")
    print(yell(tekst))
    