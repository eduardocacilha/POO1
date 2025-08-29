n = int(input())
soma = 0
contador = 0

while n > contador:
    x = int(input())
    for i in range(1, x, 1):   
        if x % i == 0:
            soma += i
    if soma == x:
        print(f"{x} eh perfeito")
        soma = 0
    else:
        print(f"{x} nao eh perfeito")
        soma = 0
    contador += 1



#vamoooooooooooooooooooooooooooo
















        