
import math

n = int(input())

valores = []
num = 0 

for _ in range(n):
    numeros = float(input())
    valores.append(numeros)
    
media = (sum(valores)/n)
for i in range(n):
    num += (valores[i]-media)**2
    
desvio = math.sqrt((num/(n-1)))

print(desvio)
    

    