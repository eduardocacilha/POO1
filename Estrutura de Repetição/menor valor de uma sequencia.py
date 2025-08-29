
contador = 0
n = int(input())
menor_valor = 1000

while contador < n:
    x = int(input())
    contador += 1
    if x < menor_valor:
        menor_valor = x
        
        
        
print(menor_valor)
   