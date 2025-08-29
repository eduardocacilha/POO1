import math
contador_primo = 0

def eh_primo(n):
    if n < 2:
        return False  # 0 e 1 não são primos
    
    if n == 2:
        contaodr_primo += 1
        return True  # 2 é primo

    if n % 2 == 0:
        return False  # Números pares maiores que 2 não são primos

    raiz = int(math.sqrt(n))  # Calcula a raiz quadrada de n

    for i in range(3, raiz + 1, 2):  # Testa apenas os ímpares
        if n % i == 0:
            return False  # Se for divisível por algum número, não é primo
    contador_primo += 1
    return True  # Se passou pelo loop, é primo


# Entrada do usuário
n = int(input())
print(eh_primo(n))  # Chamada da função