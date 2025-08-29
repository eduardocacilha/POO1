import math

a = int(input())
b = int(input())
c = int(input())

if a==b==c:
    print("equilatero")
elif a==b!=c or a==c!=b or c==b!=a:
    print("isosceles")
else: 
    print("escaleno")
    