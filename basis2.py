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
    >>> time_to_24_hours("11:32 AM")
    '11:32'
    >>> time_to_24_hours("12:32 AM")
    '0:32'
    >>> time_to_24_hours("9:32 PM")
    '21:32'
    >>> time_to_24_hours("3:45 PM")
    '15:45'
    
    """
    p = ''
    for index in range(2):
        p += s[index]
    niet = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11']
    wel = ['13', '14', '15', '16','17', '18','19', '20','21', '22','23']
    nieuwe_tijd = ''
    if 'AM' in s:
        if '12' in s:
            nieuwe_tijd += '0'
            for x in range(2, len(s) - 3):
                nieuwe_tijd += s[x]
        else:
            for x in range(len(s) - 3):
                nieuwe_tijd += s[x]
        
    elif 'PM' in s:
        if '12' in s:
            for x in range(1, len(s) - 3):
                nieuwe_tijd += s[x]
        else:
            for i in range(len(niet)):
                if niet[i] in p:
                    nieuwe_tijd += wel[i]
            for x in range(1, len(s) - 3):
                nieuwe_tijd += s[x]
    return nieuwe_tijd
    


def remove_numbers(lst1: list[object]) -> list[str]:
    """
    >>> remove_numbers(['1. these', '2. stories', '3. wear', '4. scars', '5. stretchmarks', '6. wrinkles'])
    ['these', 'stories', 'wear', 'scars', 'stretchmarks', 'wrinkles']
    >>> remove_numbers([''])
    []
    >>> remove_numbers(['these', 'stories', 'wear'])
    ['these', 'stories', 'wear']
    >>> remove_numbers(['1.', '1.', '1.'])
    ['', '', '']
    """
    nieuw = ''
    nieuwe_lijst = []
    if lst1 == ['']:
        return nieuwe_lijst
    for woord in lst1:
        for letter in woord:
            if letter not in '1234567890. ':
                nieuw += letter
        nieuwe_lijst.append(nieuw)
        nieuw = ''
    return nieuwe_lijst
    
def rotations(s: str) -> list[str]:
    """
    >>> rotations('happy!')
    ['happy!', 'appy!h', 'ppy!ha', 'py!hap', 'y!happ', '!happy']
    >>> rotations('')
    []
    >>> rotations('happy')
    ['happy!', 'appy!h', 'ppy!ha', 'py!hap', 'y!happ', '!happy']
    """
    woord = ''
    nieuwe_lijst = []
    if s != '':
        nieuwe_lijst.append(s)
    i = 0
    for letter in range(len(s) - 1):
        for index in range(i + 1, len(s)):
            woord += s[index]
        if i == 0:
            woord += s[i]
        else:
            for index in range(i + 1):
                woord += s[index]
        nieuwe_lijst.append(woord)
        i += 1
        woord = ''
    return nieuwe_lijst
        
        
    
                
            
                    
                
                
            
            