import math

salario_base = 2500
horas_totais = int(input())
hora_normal = salario_base/horas_totais
hora_extra = int(input())
ganho_extra = hora_extra*1.2
ss = salario_base*0.09
ir = salario_base*0.13

salario_liquido = salario_base - ss - ir + ganho_extra

print(salario_base)
print(ss)
print(ir)
print(salario_liquido)
