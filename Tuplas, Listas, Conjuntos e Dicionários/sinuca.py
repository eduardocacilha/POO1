n = int(input())
bolas = [int(x) for x in input().split()]

todas_linhas = []
todas_linhas.append(bolas)

while len(todas_linhas[-1]) > 1:
    linha_anterior = todas_linhas[-1]
    nova_linha = []
    for i in range(len(linha_anterior) - 1):
        if linha_anterior[i] == linha_anterior[i + 1]:
            nova_linha.append(1)    # preta
        else:
            nova_linha.append(-1)   # branca
    todas_linhas.append(nova_linha)

cor = todas_linhas[-1][0]

if cor == 1:
    print("preta")
else:
    print("branca")