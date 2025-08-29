l = int(input())
o = input()

matriz = []
for i in range(12):
    linha = []  # cria uma nova linha
    for j in range(12):
        linha.append(float(input()))  # adiciona elementos na linha
    matriz.append(linha)  # adiciona a linha na matriz
     
resultado = 0
if o == 'S':
    resultado = sum(matriz[l])
else:
    resultado = sum(matriz[l])/12

        
print(f"{resultado:.1f}")