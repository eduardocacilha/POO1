import math

capital = float(input())
meses = int(input())
taxa = float(input())

montante = capital*((taxa/100) + 1)**meses

print(round(montante, 2))