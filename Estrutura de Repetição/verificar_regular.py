n = int(input())

if n == 1:
    print(False)  # 1 não é um número regular
else:
    while n % 2 == 0 or n % 3 == 0 or n % 5 == 0:
        if n % 2 == 0:
            n //= 2
        elif n % 3 == 0:
            n //= 3
        elif n % 5 == 0:
            n //= 5

    print(n == 1)  # Se n virou 1, é regular (True); senão, é False.