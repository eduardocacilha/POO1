o = input()
matriz = []

for i in range(12):
    linha = []
    for j in range(12):
        linha.append(float(input()))
        
    matriz.append(linha)
    
soma = 0    
if o == "S":
    for l in range(5):
        for c in range(l+1, 11-l, 1): 
                soma += matriz[l][c]
    print(f"{soma:.1f}")

else:
    for l in range(5):
        for c in range(l+1, 11-l, 1): 
                soma += matriz[l][c]
    media = soma/30
    print(f"{media:.1f}")
        
   

