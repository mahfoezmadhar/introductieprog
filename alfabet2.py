def compare(word1: str, word2: str) -> int:
    """
    >>> compare('taylor', 'Lana')
    -1
    >>> compare('shark', 'sword')
    1
    >>> compare('Daantje', 'Daan')
    -1
    >>> compare('amanda', 'Amanda')
    0

    """
    word1 = word1.lower()
    word2 = word2.lower()
    i = 0
    if word1 == word2:
        return 0
    if len(word1) >= len(word2):
        if len(word1) > len(word2):
            return -1
        while i < len(word2) and i < len(word2):
            if word1[i] < word2[i]:
                return 1
            elif word1[i] == word2[i]:
                i += 1 
            elif word1[i] > word2[i]:
                return -1 
            else:
                return -1
    elif len(word1) < len(word2):
        return 1
        while i < len(word1) and i < len(word1):
            if len(word1) < len(word2):
                return 1
            if word1[i] < word2[i]:
                return 1
            elif word1[i] == word2[i]:
                i += 1 
            elif word1[i] > word2[i]:
                return -1 

        
        

if __name__ == '__main__':
    word1 = input("Woord 1: ")
    word2 = input("woord 2: ")
    if compare(word1, word2) == 1: 
        print(f"{word1} first")
    elif compare(word1, word2) == -1: 
        print(f"{word2} first")
    elif word1 == word2:
        print("No need to decide!")