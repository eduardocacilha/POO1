n = int(input())  
menor_valor = int(input())
segundo_menor = 1000
contador = 1  

while contador < n:
    x = int(input())
    if x < menor_valor:
        segundo_menor = menor_valor
        menor_valor = x
    elif menor_valor < x < segundo_menor:
        segundo_menor = x
    elif segundo_menor == 1000:
        segundo_menor = menor_valor
    contador += 1

print(segundo_menor)