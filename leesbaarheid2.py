def calculate_grade(text: str) -> int:
    """
    Bepaalt aantal letters, woorden en zinnen van de tekst,
    en roept coleman_liau aan om grade te berekenen.
    
    >>> calculate_grade("One fish. Two fish. Red fish. Blue fish.")
    
    >>> calculate_grade("Congratulations! Today is your day. You're "
    ...     "off to Great Places! You're off and away!")
    
    >>> calculate_grade("There are more things in Heaven and Earth, "
    ...     "Horatio, than are dreamt of in your philosophy.")
    
    """
    letters = 0
    words = 1
    sentences = 0
    for index in text:
        if index not in "!., ":
            aantal_letters += 1
        elif index in " ":
            aantal_zinnen += 1
        elif index in "!.?":
            aantal_zinnen += 1
    return coleman_liau(words, sentences, letters)
    

def coleman_liau(words: int, sentences: int, letters: int) -> int:
    """
    >>> coleman_liau(100, 5, 500)
    12
    >>> coleman_liau(100, 10, 400)
    5
    >>> coleman_liau(100, 20, 300)
    -4
    >>> coleman_liau(100, 2, 600)
    19
    >>> coleman_liau(8, 4, 29)
    -9
    """
    L = 100 * (letters / words)
    S = 100 * (sentences / words)
    CLI = 0.0588 * L - 0.296 * S - 15.8
    return round(CLI)
    
if __name__ == '__main__':
    text = input("Tekst: ")
    grade = calculate_grade(text)

    if grade < 1:
        print("Below Grade 1")
    elif grade >= 16:
        print("Grade 16+")
    else:
        print(f"Grade {grade}")
    

