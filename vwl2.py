def remove_vowels(tekst: str) -> str:
    """
    
    
    
    """
    nieuwe_zin = ""
    for index in tekst:
        if index.lower() not in "aeiou":
            nieuwe_zin += index.lower
            