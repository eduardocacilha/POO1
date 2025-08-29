
n, s = [int(w) for w in input().split()]
menor_saldo = s
contador = 0


while n > contador:
    movimentacao = int(input())
    s += movimentacao
    if s < menor_saldo:
        menor_saldo = s
        
    contador += 1
    
    
    
print(menor_saldo)
    
