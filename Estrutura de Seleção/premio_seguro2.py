import math

valor_carro = float(input())
sexo = input()
idade = int(input())

valor_base = valor_carro*0.1


#caso masculino
if sexo == "M" and idade <=24:
    valor_base = 1*valor_base
elif sexo == "M" and idade <=33:
    valor_base = valor_base - valor_base*0.1
elif sexo == "M" and idade >= 33:
    valor_base = valor_base -  valor_base*0.2
    
#caso feminino
    
elif sexo == "F" and idade <=24:
    valor_base = valor_base - 0.05*valor_base
elif sexo == "F" and idade <=33:
    valor_base = valor_base - valor_base*0.2
else:
    valor_base = valor_base - valor_base*0.35
    
premio = valor_base

print(premio)