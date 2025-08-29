import math

a, b = [int(w) for w in input().split()]


if b % a == 0: 
    r = "São múltiplos"
else:
    r = "Não são múltiplos"
    
print(r)