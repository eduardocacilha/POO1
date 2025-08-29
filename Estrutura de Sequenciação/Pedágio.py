import math


x, y = [int(w) for w in input().split()]
a, b = [int(w) for w in input().split()]

custo_total = (x*a) + ((x//y)*b)

print(custo_total)