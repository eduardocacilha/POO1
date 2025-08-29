import math

num_competidores, qtd_total_folhas, qtd_folhas_competidor = [int(w) for w in input().split()]
S = "suficiente"
N = "insuficiente"
if qtd_total_folhas//num_competidores >= qtd_folhas_competidor:
    print(S)
else:
    print(N)

