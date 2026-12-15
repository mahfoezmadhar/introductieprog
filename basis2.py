def switch_case(s:str) -> str:
    """
    >>> switch_case('Hello, world!')
    'hELLO, WORLD!'
    >>> switch_case('HALLo')
    'hallO'
    >>> switch_case('')
    ''
    >>> switch_case('OPSCHIETEN!')
    'opschieten!'
    
    """
    woord = ''
    for letter in s:
        if letter.isupper():
            woord += letter.lower()
        elif letter.islower():
            woord += letter.upper()
        else:
            woord += letter
    return woord
            
def time_to_24_hours(s: str) -> str:
    """
    
    
    """