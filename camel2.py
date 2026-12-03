def convert(tekst: str) -> str:
    """
    >>> convert('check')
    'check'
    >>> convert('convertInput')
    'convert_input'
    >>> convert('readFromFile')
    'read_from_file'
    
    """
    nieuwe_tekst = ""
    for index in tekst:
        if index.islower():
            nieuwe_tekst += index
        elif index.isupper():
            nieuwe_tekst += '_' + index.lower()
    return nieuwe_tekst
        
        
if __name__ == '__main__':
if __name__ == '__main__':
    text = input("camelCase: ")
    print(f"snake_case: {convert(text)}")