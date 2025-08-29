def fatorial(n):
    fatorial = 1
    for i in range(n, 1, -1):
        fatorial *= i
    return fatorial

n = 1

while fatorial(n) <= n**10:
    n += 1

print(n)  # Apenas imprime n, sem elevar ao quadrado!
