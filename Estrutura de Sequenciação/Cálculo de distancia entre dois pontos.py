import math
 
x1, y1 = map(float, input().split()) #split pega 2 valores na mesma linha
x2, y2 = map(float, input().split())


distancia = round(math.sqrt(((y2-y1)**2 + (x2-x1)**2)), 4)

print(distancia)
