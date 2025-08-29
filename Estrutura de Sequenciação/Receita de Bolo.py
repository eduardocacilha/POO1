import math

x, y, z = [int(w) for w in input().split()]

bolo_inteiro = x/2 + y/3 + z/5
max_bolo = bolo_inteiro//3

print(max_bolo)