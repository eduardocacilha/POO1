import math

n = int(input())

Min = round(n/math.log(n), 1)
Max = round(1.25506*n/math.log(n), 1)

print(Min," ", Max)