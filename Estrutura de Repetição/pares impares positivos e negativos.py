import math

contador_pares = 0
contador_positivo = 0
contador_impar = 0
contador_negativo = 0
i = 0


while i < 5:
    num = float(input("Digite um número: "))
    
    if num % 2 == 0:
        contador_pares += 1
    else:
        contador_impar += 1
    
    if num > 0:
        contador_positivo += 1
    elif num < 0:  
        contador_negativo += 1
    i += 1
    
print(contador_pares)
print(contador_impar)
print(contador_positivo)
print(contador_negativo)