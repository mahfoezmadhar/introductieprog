def shout(tekst: str) -> str:
    
    """
    >>> shout('Who the hell put the muffins the freezer?')
    
    
    """
    nieuwe_tekst = ""
    for index in tekst:
        nieuwe_tekst += index.upper()
    return nieuwe_tekst