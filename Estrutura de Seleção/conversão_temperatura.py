import math

escala_origem = input()
temp_origem = float(input())
escala_destino = input()


match escala_origem:
    case 'k':
        temp_celsius = temp_origem - 273.15
    case 'f':
        temp_celsius = (temp_origem-32)*5/9
    case 'r':
        temp_celsius = (temp_origem-491.67)*5/9
    case 'c':
        temp_celsius = temp_origem
        

match escala_destino:
    case 'k':
        temp_destino = temp_celsius + 273
    case 'f':
        temp_destino = temp_celsius*9/5 + 32
    case 'r':
        temp_destino = temp_celsius*9/5 + 491.67
    case 'c':
        temp_destino = temp_celsius
        
        
print(temp_destino)
        
