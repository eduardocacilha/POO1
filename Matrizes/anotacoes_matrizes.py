matriz = [[10, 20, 30, 40],
          [-5, -7, -3, -2],
          [47, 43, 49, 53]]

j = 0
soma = 0
for i in range(len(matriz)):
    soma += matriz[i][j]
    
print(soma)
    

# listas de listas em que para indexar usamos dois argumentos
# para acessar o numero de linhas usamos len(matriz)
# para acessar o numero de colunas usamos len(matriz[0])
# o primeiro argumento matriz[0] refere-se a primeira linha
# o segundo argumento da matriz[0][0] refere-se ao elemento

# como gerar a matriz

for i in range(11):
    linha = []  # cria uma nova linha
    for j in range(11):
        linha.append(float(input()))  # adiciona elementos na linha
    matriz.append(linha)  # adiciona a linha na matriz