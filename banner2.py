def longest_word_from_list(nieuwe_lijst: list[str]) -> str:
    
    """
    >>> longest_word_from_list(["la", "Margherita", "Vita"])
    'Margherita'
    >>> longest_word_from_list(["kat"])
    'kat'
    """
    langste_woord = ""
    for woord in nieuwe_lijst:
        if len(woord) > len(langste_woord):
            langste_woord = woord
    return langste_woord
    
def print_banner(nieuwe_lijst: list[str]) -> None:
    
    """
    >>> print_banner(["Margherita", "Tutta", "la", "Vita"])
    ##########
    Margherita
    Tutta
    la
    Vita
    ##########
    >>> print_banner(["Hoi"])
    ###
    Hoi
    ###
    """
    x = longest_word_from_list(nieuwe_lijst)
    print('#' * len(x))
    for woord in nieuwe_lijst:
        print(woord)
    print('#' * len(x))
    
    
def string_to_list(zin: str) -> none:
    """
    >>> string_to_list("Margherita Tutta la Vita")
    ['Margherita', 'Tutta', 'la', 'Vita']
    >>> string_to_list('')
    []
    
    """
    nieuw_woord = ""
    nieuwe_lijst = []
    for letter in zin:
        if letter == '':
            return nieuwe_lijst
        if letter not in " ":
            nieuw_woord += letter
        else:
            nieuwe_lijst.append(nieuw_woord)
            nieuw_woord = ""
    nieuwe_lijst.append(nieuw_woord)
    
    return nieuwe_lijst
    
if __name__ == '__main__':
    zin = input()
    print_banner(string_to_list(zin))
    

        