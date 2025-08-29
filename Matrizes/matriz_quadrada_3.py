
while True:

    n = int(input())
    if n == 0:
        break
    tam = len(str(2 ** ((n-1)*2)))
    for l in range(n):
        listas = []
        for exp in range(l, l+n):
        
            listas.append(f"{2**exp:{tam}}")
        
        print(*listas)