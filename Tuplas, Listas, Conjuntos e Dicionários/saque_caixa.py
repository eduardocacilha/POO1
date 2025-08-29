n = int(input())
cedulas = []

for _ in range(n):
    valor = float(input())
    qtd = int(input())
    cedulas.append([valor, qtd])

valor_tot = float(input())

usadas = [0] * n

for i in range(n - 1, -1, -1):
    valor_nota, qtd_disponivel = cedulas[i]
    max_usar = int(valor_tot // valor_nota)
    usar = min(max_usar, qtd_disponivel)
    usadas[i] = usar
    valor_tot -= usar * valor_nota


for i in range(len(usadas)):
    if i == len(usadas) - 1:
        print(usadas[i])   
    else:
        print(usadas[i], end=' ') 