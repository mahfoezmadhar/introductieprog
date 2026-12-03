def compare(word1: str, word2: str) -> int:
    """
    >>> compare('taylor', 'Lana')
    'Lana'
    >>> compare('shark', 'sword')
    'shark'

    """
    i = 0
    if len(word1) >= len(word2)
        while i <= len(word2) and i <= len(word2):
            if word1[i] < word2[i]:
                return 1
            elif word1[i] == word2[i]:
                i += 1 
            elif word1[i] > word2[i]:
                return -1 
            else:
                return -1
    else:
        if len(word1) >= len(word2):
            while i <= len(word2) and i <= len(word2):
                if word1[i] < word2[i]:
                    return 1
                elif word1[i] == word2[i]:
                    i += 1 
                elif word1[i] > word2[i]:
                    return -1 
                else:
                    return -1
        
        

if __name__ == '__main__':
    word1 = input("Woord 1: ")
    word2 = input("woord 2: ")
    if compare(word1, word2) == 1: 
        print(f"{word1} first")
    elif compare(word1, word2) == -1: 
        print(f"{word2} first")
    else:
        print("No need to decide!")