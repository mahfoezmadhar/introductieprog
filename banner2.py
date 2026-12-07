def longest_word_from_list(lst: list[str]) -> str:
    
    """
    >>> string_to_list("Margherita Tutta la Vita")
    ['Margherita', 'Tutta', 'la', 'Vita']
    >>> string_to_list("Hoi")
    ['Hoi']
    """
    langste_woord = ""
    for woord in lst:
        if len(woord) > len(langste_woord):
            langste_woord = woord
    return langste_woord
    
def print_banner(lst: list[str]) -> None:
    
    """
    >>> longest_word_from_list(["la", "Margherita", "Vita"])
    'Margherita'
    >>> longest_word_from_list(["kat"])
    'kat'
    
    """
    
    
def string_to_list(woord: str) -> list[str]:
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