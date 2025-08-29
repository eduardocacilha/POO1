n = int(input())  
lista_numeros = []
produto = 1
for num in range(n):  
    numero = float(input())
    lista_numeros.append(numero)

for i in range(n):
    produto *= lista_numeros[i]
    
    
media_geometrica = produto**(1/n)

print(media_geometrica)
    

