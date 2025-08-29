import math
n, m = [int(x) for x in input().split()]
matriz = [[int(x) for x in input().split()] for _ in range(n)]
maior_soma = - math.inf

#somando linhas
for i in range(len(matriz)):
    if sum(matriz[i]) > maior_soma:
        maior_soma = sum(matriz[i])
#somando colunas
for c in range(m):
    soma_coluna = 0
    for l in range(n):
        soma_coluna += matriz[l][c]
    if soma_coluna > maior_soma:
        maior_soma = soma_coluna
        
        
print(maior_soma)
