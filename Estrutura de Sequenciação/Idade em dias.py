import math

d_totais = int(input())

d_anos = d_totais//365

d_meses = (d_totais%365)//30

d_dias = (d_totais%365)%30

print(d_anos, ":", d_meses, ":", d_dias)



