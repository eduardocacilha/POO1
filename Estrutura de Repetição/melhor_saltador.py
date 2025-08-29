n = int(input())
contador = 0
maior_marca = 0
nome_maior = ""

while contador < n:
    dados = input().split()
    salto1 = float(dados[0])
    salto2 = float(dados[1])
    salto3 = float(dados[2])
    nome = ' '.join(dados[3:])

    melhor_salto = max(salto1, salto2, salto3)

    if melhor_salto > maior_marca:
        maior_marca = melhor_salto
        nome_maior = nome

    contador += 1

print(nome_maior)