n = int(input())
cont = 0
for _ in range(n):
    cont += 1
    l, c, i, j = [int(x) for x in input().split()]
    i -= 1
    j -= 1
    mat = [[int(x) for x in input().split()] for _ in range(l)]
    for lin in range(l):
        for col in range(c):
            estrago = max(1, 10 - max(abs(lin-i), abs(col-j)))
            mat[lin][col] += estrago
    print(f"Parede {cont}:")
    for linha in mat:
        print(*linha)
            
    

