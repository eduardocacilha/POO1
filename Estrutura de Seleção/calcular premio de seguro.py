import math

valor = float(input())
classe = (input())
procedencia = input()
idade = int(input())


#desconto de acordo com a procedencia no valor base - match case

match procedencia:
    case "nacional":
        valor_base = valor * 0.10  # 10% do valor do veículo
    case "estrangeira":
        valor_base = valor * 0.15  # 15% do valor do veículo
        
        
        
desconto_idade = 0

#desconto de acordo com a idade - if
if idade > 24:
    desconto_idade = valor_base*0.10
    
        
#desconto de acordo com as classes - match case

valor_base2 = 0

match classe:
    case "A":
        valor_base2 = 0.30 * valor_base
    case "B":
        valor_base2 = 0.2 * valor_base
    case "C":
        valor_base2 = 0.1 * valor_base
    case "D":
        valor_base2 = 0.05 * valor_base
    case "E":
        valor_base2 = 0  # Sem desconto
    

    
    
premio = valor_base - valor_base2 - desconto_idade

print(f"{premio:.2f}")





