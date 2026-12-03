def shout(tekst: str) -> str:
    
    """
    >>> shout('Who the hell put the muffins the freezer?')
    'WHO THE HELL PUT THE MUFFINS THE FREEZER?'
    >>> shout('hallo')
    'HALLO'
    >>> shout('mijn naam is mooi!')
    'MIJN NAAM IS MOOI!'
    
    """
    nieuwe_tekst = ""
    for index in tekst:
        nieuwe_tekst += index.upper()
    return nieuwe_tekst
    
if __name__ == '__main__':
    tekst = input("")
    print(shout(tekst))