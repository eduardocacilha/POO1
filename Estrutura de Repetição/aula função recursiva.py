def fatorial(n):
    fatorial = 1
    for i in range(n, 1, -1):
        fatorial *= i
    return fatorial


# agora usando função recursiva
def fatorial_rec(n):
    if n == 0:
        return 1
    else:
        return n*fatorial_rec(n-1)
    
j = int(input())
print(fatorial_rec(j))


#fibonacci

def fibonacci_rec(n):
    if n <= 2:
        return 1
    else:
        return fibonacci_rec(n-1) + fibonacci_rec(n-2)
    
n = int(input())
print(fibonacci_rec(n))


def fibonacci(n-2): # pq não funciona pra 1 e 2
    a = 1
    b = 1
    c = 1
    for _ in range(n):  #usamos for porque sabemos quantas vezes iremos repetir
        c = a + b
        a = b
        b = c
    return c



## primo ou não

# para ser primo só pode ser divisivel por 1 e por n logo entre um m>1 e m<n se houver um numero que divide podemos negar que é primo


import math

def eh_primo(n):
    if n ==1:
        eh_primo = False
    elif n != 2 amd n % 2 == 0:
        eh_primo = False
    else:
    eh_primo = True
    raiz = math.sqrt(n)
    for i in range(3,raiz + 1, 2): ## +1 porque o range só admite inteiros
        if n % i == 0:
            eh_primo = False
            break
    return eh_primo

n = int(input())
print(eh_primo(n))

