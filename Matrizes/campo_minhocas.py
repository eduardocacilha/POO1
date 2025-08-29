import math
n, m = [int(x) for x in input().split()]
maior_soma = - math.inf

matriz = [[int(x) for x in input().split() for _ in range(n)]]

#somando linhas
for i in range(len(matriz)):
    if sum(matriz[i]) > maior_soma:
        maior_soma = sum(matriz[i])
#somando colunas
for _ in range(n):
    soma_coluna = 0
    for l in range(n):
        for c in range(m):
            if l == c:
                soma_coluna += matriz[l][c]
    if soma_coluna > maior_soma:
        maior_soma = soma_coluna
        
        
print(maior_soma)