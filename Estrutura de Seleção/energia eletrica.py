import math

consumo = int(input())

if consumo <= 30:
    gasto_total = consumo*0.09556
elif consumo <= 100:
    gasto_total = (consumo-30)*0.16698 + 30*0.09556
elif consumo <= 200:
    gasto_total = (consumo-100)*0.25052 + 30*0.09556 + 70*0.16698
else:
    gasto_total = (consumo-200)*0.27836 + 30*0.09556 + 70*0.16698 + 100*0.25052
    
    
print(f"{gasto_total:.2f}")

    