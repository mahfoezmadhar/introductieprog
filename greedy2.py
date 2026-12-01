def count_coins(cents: int) -> int:
    """
    Berekent het minimale aantal munten (25, 10, 5 en 1 cent)
    waarmee het bedrag `cents` kan worden teruggegeven.
    """
    aantal_munten = 0
    while cents >= 25:
        cents -= 25
        aantal_munten += 1
    while cents >= 10:
        cents -= 10
        aantal_munten += 1
    while cents >= 5:
        cents -= 5
        aantal_munten += 1
    while cents >= 1:
        cents -= 1
        aantal_munten += 1

if __name__ == '__main__':
    <Vraag om het bedrag tot het geldig is, zet het om naar centen,
    roep de functie aan en print het aantal munten>