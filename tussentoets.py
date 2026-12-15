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
    
    
    """
    nieuwe_lijst = []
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
    nieuw = ''
    for index in range(len(s)):
        j = 0
        if index <= len(counts):
            i = counts[index]
            while j < i:
                nieuw += s[index]
                j += 1
        for index in range(index, len(s)):
            nieuw += s[index]
    return nieuw
        
            
            
            