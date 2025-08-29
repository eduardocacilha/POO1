import math

a = float(input())
b = float(input())
c = float(input())

media = (a+b+c)/3

if media >= 9 and media <= 10:
    print("otimo")
elif media < 9 and media >= 7.5:
    print("bom")
elif media < 7.5 and media >= 6:
    print("suficiente")
else:
    print("insuficiente")