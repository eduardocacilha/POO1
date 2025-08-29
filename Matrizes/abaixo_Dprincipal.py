o = input()
matriz = []

for i in range(12):
    linha = []
    for j in range(12):
        linha.append(float(input()))
        
    matriz.append(linha)
    
soma = 0    
if o == "S":
    for l in range(1, 12):
        for c in range(0, l):
            soma += matriz[l][c]
    print(f"{soma:.1f}")
else:
    for l in range(1, 12):
        for c in range(1, 12, l-1):
            soma += matriz[l][c]
    media = soma/66
    print(f"{media:.1f}")
    
            