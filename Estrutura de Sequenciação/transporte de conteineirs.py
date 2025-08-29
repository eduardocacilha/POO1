import math

x, y, z = [int(w) for w in input().split()]
a, b, c = [int(w) for w in input().split()]

resultado = ((a//x))*((b//y))*((c//z))

print(resultado)