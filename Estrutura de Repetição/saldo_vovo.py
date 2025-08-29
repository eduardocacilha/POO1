n, s = [int(w) for w in input().split()]
menor_saldo = s




for _ in range(n):
    movimentacao = int(input())
    s += movimentacao
    if s < menor_saldo:
        menor_saldo = s

print(menor_saldo)