


altura_pulo, qtdade = [int(x) for x in input().split()]
altura_canos = [int(x) for x in input().split()]

for i in range(len(altura_canos)-1):
    if altura_canos[i+1] - altura_canos[i] > altura_pulo:
        print('GAME OVER')
        break
    elif i == len(altura_canos)-2:
        print('YOU WIN')