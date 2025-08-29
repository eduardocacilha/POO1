def eh_quadrado_magico(matriz, n):
    soma_inicial = sum(matriz[0])

    #verificando se a soma das linhas é igual
    for i in range(1, n):
        if sum(matriz[i]) != soma_inicial:
            return False
            
    #verificando se a soma das colunas é igual
    for c in range(n):
        soma_c = 0
        for l in range(n):
            soma_c += matriz[l][c]
        if soma_c != soma_inicial:
            return False
            
    #verificando se a soma da diagonal principal é igual
    soma_dp = 0
    for i in range(n):
        soma_dp += matriz[i][i]
    if soma_dp != soma_inicial:
        return False
        
    #verificando se a soma da diagonal secundária é igual
    soma_ds = 0
    for l in range(n):
        
        soma_ds += matriz[l][n - 1 - l]
    
    if soma_ds != soma_inicial:
        return False
        
    # Se passou por todas as verificações, retorna True
    return True

# leitura das entradas
n = int(input())
matriz =[]

for i in range(n):
    linha = [int(x) for x in input().split()]
    matriz.append(linha)
    
resultado = eh_quadrado_magico(matriz, n)
print(resultado)