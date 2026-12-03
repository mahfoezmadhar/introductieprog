def check_input(dna: str) -> bool:
    """
    >>> check_input('hallo')
    False
    >>> check_input('ATGCTGA')
    True
    >>> check_input('hoi')
    False
    
    """
    for letter in dna:
        if letter.lower() not in "actg":
            return False
    return True

def transcribe_dna_to_rna(dna: str) -> str:
    """
    Schrijft een string met DNA-elementen in hoofd- en/of kleine
    letters om naar een string met RNA-elementen (als hoofdletters).
    Ga ervan uit dat een valide string wordt gegeven (dus geen
    check aanroepen).
    """
    rna = ""
    for index in dna:
        if index.lower() == 'a':
            rna += 'U'
        elif index.lower() == 'g':
            rna += 'C'
        elif index.lower() == 'c':
            rna += 'G'
        elif index.lower() == 't':
            rna += 'A'
    return rna

if __name__ == '__main__':
    dna = input("DNA: ")

    if check_input(dna):
        rna = transcribe_dna_to_rna(dna)
        print(f"RNA: {rna}")
    else:
        print("That is not a valid DNA string")