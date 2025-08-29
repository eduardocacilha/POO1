teste_n = 0
while True:
    n_a, n_v = [int(x) for x in input().split()]
    if n_a == 0 and n_v == 0:
        break
    d = {}
    for _ in range(n_v):
        x, y = [int(x) for x in input().split()]
        d[y] = d.get(y, 0) + 1  
        d[x] = d.get(x, 0) + 1
        
    teste_n +=1
    
    max_d = max(d.values())  #Encontra o valor máximo de fluxo
    aeroportos_max = [a for a, f in d.items() if f == max_d]  # Filtra aeroportos com fluxo máximo
    aeroportos_max.sort()
    print(f"Teste {teste_n}")
    print(*aeroportos_max)  #Imprime os aeroportos separados por espaço
    print()  