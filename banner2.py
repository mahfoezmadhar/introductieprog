def longest_word_from_list(lst: list[str]) -> str:
    
    """
    >>> longest_word_from_list(["la", "Margherita", "Vita"])
    'Margherita'
    >>> longest_word_from_list(["kat"])
    'kat'
    """
    langste_woord = ""
    for woord in lst:
        if len(woord) > len(langste_woord):
            langste_woord = woord
    return langste_woord
    
def print_banner(lst: list[str]) -> None:
    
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
    x = longest_word_from_list(lst)
    for index in range(len(x)):
        print('#', end = '')
    print()
    for woord in lst:
        print(woord)
    for index in range(len(x)):
        print('#', end = '')
    print()
    return ()
    
    
def string_to_list(zin: str) -> list[str]:
    """
    >>> string_to_list("Margherita Tutta la Vita")
    ['Margherita', 'Tutta', 'la', 'Vita']
    >>> string_to_list("Hoi")
    ['Hoi']
    
    """
    nieuw_woord = ""
    nieuwe_lijst = []
    for letter in zin:
        if letter not in " ":
            nieuw_woord += letter
        else:
            nieuwe_lijst.append(nieuw_woord)
            nieuw_woord = ""
    nieuwe_lijst.append(nieuw_woord)
    
    return nieuwe_lijst
    
if __name__ == '__main__':
    zin = input("")
    print(print_banner(string_to_list(zin)))
        