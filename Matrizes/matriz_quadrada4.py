
while True:
    try:
        n = int(input())

        matriz = [[0 for _ in range(n)] for _ in range(n)]

        #dprincipal e dsecundaria
        for i in range(len(matriz)):
            matriz[i][i] = 2
            matriz[i][n-1-i] = 3
        #quadrado de 1
        tam = n//3
        for l in range(tam, n-tam):
            for c in range(tam, n-tam):
                matriz[l][c] = 1
        #preencher meio com 4
        matriz[n//2][n//2] = 4
        
        for linha in matriz:
            str_lin = ''
            for num in linha:
                str_lin += str(num)
            print(str_lin)
        print()
    except EOFError:
        break







