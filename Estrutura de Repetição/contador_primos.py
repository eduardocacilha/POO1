import math


def eh_primo(n):
    if n < 2:
        return False  # 0 e 1 não são primos
    
    if n == 2:
        return True  # 2 é primo

    if n % 2 == 0:
        return False  # Números pares maiores que 2 não são primos

    raiz = int(math.sqrt(n))  # Calcula a raiz quadrada de n

    for i in range(3, raiz + 1, 2):  # Testa apenas os ímpares
        if n % i == 0:
            return False  # Se for divisível por algum número, não é primo

    return True  # Se passou pelo loop, é primo

x = int(input())
y = int(input())

contador = 0  # Inicializa o contador de primos
for i in range(x, y + 1):  # Percorre de x até y
    if eh_primo(i):  
        contador += 1

print(contador)