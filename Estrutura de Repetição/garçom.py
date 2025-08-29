import math

n = int(input())

i = 0
copos_quebrados = 0

while i < n:
    latas = int(input())
    copos = int(input())
    
    if latas > copos:
        copos_quebrados += copos
    i += 1
        


print(copos_quebrados)
        