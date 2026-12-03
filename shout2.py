def shout(tekst: str) -> str:
    
    """
    >>> shout()
    
    """
    nieuwe_tekst = ""
    for index in tekst:
        nieuwe_tekst += index.upper()
    return nieuwe_tekst