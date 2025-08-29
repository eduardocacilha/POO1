n = int(input()) # numero de partidas
i = 0
soma_a = 0
soma_b = 0
i_n = 0

while n > i:
    a, b = [int(w) for w in input().split()]
    soma_a += a
    soma_b += b
    i += 1
    if n == i and soma_a > soma_b:
        nome_ganhador = 'Aldo'
        i_n += 1
        print(f"Teste {i_n}")
        print(nome_ganhador)
        print()
        soma_a = 0
        soma_b = 0
        i = 0
        n = int(input())
    
    elif n == i and soma_b > soma_a:
        nome_ganhador = 'Beto'
        i_n += 1
        print(f"Teste {i_n}")
        print(nome_ganhador)
        print()
        soma_a = 0
        soma_b = 0
        i = 0
        n = int(input())
    
    
