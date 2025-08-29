
while True:
    frase = input().lower()
    if frase == '*':
        break

    frase = input.lower()

    nbf = frase.count(' ' +frase[0])
    nb = frase.count(' ')

    eh_tautograma = nbl == nb

    saida = 'Y' if eh_tautograma else 'N'
    print(saida)


