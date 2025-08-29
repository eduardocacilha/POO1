total = int(input())

soma = 0

media = soma/total

contador = 0
while contador < total:
    valor = float(input())  # Lê o número real
    soma += valor           # Adiciona à soma
    contador += 1           # Atualiza o contador

media = soma/total


print(f"{media:.3f}")