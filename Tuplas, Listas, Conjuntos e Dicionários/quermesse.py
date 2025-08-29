teste = 0
while True:
    n = int(input())
    if n == 0:
        break
    pessoas = input().split()
    for i in range(n):
        if int(pessoas[i]) == i+1:
            teste += 1
            ganhador = i+1
            print(f"Teste {teste}")
            print(ganhador)
            print()
            
    