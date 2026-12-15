def split_capitalized(strs: list[str]) -> list[list[str]]:
    """
    >>> split_capitalized(['Amsterdam', 'fiets', 'Utrecht', ''])
    [['Amsterdam', 'Utrecht'], ['fiets', '']]
    >>> split_capitalized(['amsterdam', 'fiets', 'utrecht', ''])
    [[], ['amsterdam', 'fiets', 'utrecht', '']]
    >>> split_capitalized([])
    [[], []]
    >>> split_capitalized(['aMsterdam', 'fiets', 'Utrecht', ''])
    [['Utrecht'], ['aMsterdam', 'fiets', '']]
    
    
    """
    hoofdletter = []
    geen = []

    for woord in strs:
        if woord == '':
            geen.append(woord)
        elif woord[0].isupper():
            hoofdletter.append(woord)
        else:
            geen.append(woord)
    return [hoofdletter, geen]



def peak_positions(values: list[int]) -> list[int]:
    """
    >>> peak_positions([120, 135, -31, 49])
    [1, 3]
    >>> peak_positions([12])
    [0]
    >>> peak_positions([150, 20, 30, 60])
    [0, 3]
    >>> peak_positions([-100, -50, -1, -10])
    [2]
    >>> peak_positions([])
    []
    
    
    """
    nieuwe_lijst = []
    if values == []:
        return []
    if len(values) == 1:
        nieuwe_lijst.append(0)
    else:
        
        if values[0] > values[1]:
            nieuwe_lijst.append(0)
        for index in range(1, len(values) - 1):
            if(
            values[index] > values[index + 1]
            and values[index] > values[index - 1]):
        
                nieuwe_lijst.append(index)
        if values[-1] > values[-2]:
            nieuwe_lijst.append(len(values) - 1)
    return nieuwe_lijst
    
    
def repeat_charts(s: str, counts: list[int]) -> str:
    """
    >>> repeat_charts('abcde', [2, 0, 3])
    'aacccde'
    >>> repeat_charts('ab', [1, 2, 3, 0])
    'abb'
    >>> repeat_charts('', [2, 0, 3])
    ''
    >>> repeat_charts('abcde', [])
    'abcde'
    
    """
    if s == '':
        return ''
    i = 0
    nieuw = ''
    while i < len(counts) and i < len(s):
        j = 0
        while j < counts[i]:
            nieuw += s[i]
            j += 1
        i += 1
    if len(s) > len(counts):
        for index in range(i, len(s)):
            nieuw += s[index]
    return nieuw
        
        
def reverse_long_words(sentence: str, n: int) -> str:
    """
    >>> reverse_long_words('dit is een lange zin.', 3)
    'dit is een egnal zin.'
    >>> reverse_long_words('', 3)
    ''
    >>> reverse_long_words('hallo leuker.', 3)
    'ollah rekuel.'
    >>> reverse_long_words('dit is.', 5)
    'dit is.'
    
    """
    normaal = ''
    niet = ''
    nieuwe_zin = ''
    for index in sentence:
        if index not in ' .':
            normaal += index
            niet = index + niet
        elif index == ' .':
            if len(normaal) > n:
                nieuwe_zin += niet + " "
                niet = ''
                normaal = ''
            else:
                nieuwe_zin += normaal + ' '
                normaal = ''
                niet = ''
            elif index == "."
                if len(normaal) > n:
                    nieuwe_zin += niet + '.'

                else:
                    nieuwe_zin += normaal + '.'
    return nieuwe_zin
    
def select_containing(words: list[str], letters: str) -> list[str]:
    """
    >>> select_containing(['kaas', 'appel', 'vla'], 'la')
    ['appel', 'vla']
    >>> select_containing(['la', 'ma'], '')
    ['la', 'ma']
    >>> select_containing([], 'la')
    []
    >>> select_containing(['appel'], 'lappe')
    ['appel']
    """
    nieuwe_lijst = []
    bevat = ''
    for woord in words:
        for teken in letters:
            if teken in woord:
                bevat += teken
        if bevat == letters:
            nieuwe_lijst.append(woord)
        bevat = ''
    return nieuwe_lijst
        
    




            
            