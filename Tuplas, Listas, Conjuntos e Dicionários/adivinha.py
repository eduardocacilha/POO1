import math
n = int(input())

for _ in range(n):
    qtd, num_premi = [int(x) for x in input().split()]
    palpites = input().split()
    ganhador = 0
    menor_dif = math.inf
    for i in range(len(palpites)):
        difer = abs(num_premi - int(palpites[i]))
        if difer == 0:
            ganhador = i + 1
            print(ganhador)
            break
        elif difer < menor_dif:
            menor_dif = difer
            ganhador = i + 1
            
    else:
        print(ganhador)
        
