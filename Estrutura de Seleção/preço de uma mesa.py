import math

comprimento = float(input())
largura = float(input())
gavetas = int(input())
madeira = input()

area = comprimento*largura
custo_area = area*100

if area > 2:
    custo_area += 50
    
match madeira:
    case "mogno":
        custo_area += 150
    case "carvalho":
        custo_area += 125
    case _:
        custo_area = custo_area
        
custo_total = custo_area + gavetas*30
        
if custo_total < 200:
    custo_total = 200
    
print(f"{custo_total:.2f}")





