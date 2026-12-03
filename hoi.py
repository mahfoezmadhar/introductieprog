def check_length(password: str) -> bool:
    """
    >>> check_password('haiekslogvdvfdfrfre')
    True
    >>> check_password('hallodfg')
    True
    >>> check_password('')
    False
    """
    if len(password) >= 8:
        print True
    else:
        return False