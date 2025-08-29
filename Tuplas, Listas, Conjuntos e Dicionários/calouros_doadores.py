lis_cal = []
lis_nom = []
lis_cal_nom = []
n = int(input())

for calouros in range(n):
    lis_cal.append(input())
    
i = int(input())

for _ in range(i):
    doadores = input()
    lis_nom.append(doadores)
    if doadores in lis_cal:
        lis_cal_nom.append(doadores)
        
proporcao = len(lis_cal_nom)/len(lis_cal)
print(proporcao)
    

