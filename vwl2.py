def remove_vowels(tekst: str) -> str:
    """
    >>> remove_vowels('just setting up my twitter')
    'jst sttng p my twttr'
    >>> remove_vowels('hallo')
    'hll'
    >>> remove_vowels('hoe gaat het')
    'h gt ht'
    
    
    """
    nieuwe_zin = ""
    for index in tekst:
        if index not in "aeiou":
            nieuwe_zin += index
    return nieuwe_zin
    
    
if __name__ == '__main__':
    tekst = input("")
    print(remove_vowels(tekst))
            