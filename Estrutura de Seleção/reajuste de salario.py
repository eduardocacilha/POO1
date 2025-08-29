import math

salario_total = float(input())
salario_min = float(input())

salarios_min = salario_total / salario_min

if salarios_min < 1.5:
    salario_novo = 1086
elif salarios_min <= 3:
    salario_novo = salario_total*0.2 + salario_total
elif salarios_min < 5:
    salario_novo = salario_total*0.15 + salario_total
elif salarios_min > 18.3:
    salario_novo = 14480
else:
    salario_novo = salario_total*0.10 + salario_total
    
    
print(salario_novo)