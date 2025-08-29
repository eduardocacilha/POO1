import math

volume_galao = 3.6
preco_galao = 25
area_galao = 64.8

area = int(input())

galoes_usados = round(area/area_galao)
galoes_usados = max(1, galoes_usados)

valor_gasto = galoes_usados*preco_galao

print(area)
print(galoes_usados)
print(valor_gasto)
