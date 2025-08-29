import math
n, m = [int(x) for x in input().split()]
t_voltas = []
pri_valor = math.inf
seg_valor = 0
ter_valor = 0
for i in range(n):
    t_voltas.append([int(x) for x in input().split()])
    if sum(t_voltas[i]) < pri_valor:
        seg_valor = pri_valor
        pri_valor = sum(t_voltas[i])
    elif pri_valor < sum(t_voltas[i]) < seg_valor:
        ter_valor = seg_valor
        seg_valor = sum(t_voltas[i])
    elif ter_valor > sum(t_voltas[i]):
        ter_valor = sum(t_voltas[i])
lis_som = [sum(t_voltas[i]) for i in range(n)]

for i in range(n):
    if lis_som[i] == pri_valor:
        pos_pri = i+1
    elif lis_som[i] == seg_valor:
        pos_seg = i+1
    elif lis_som[i] == ter_valor:
        pos_ter = i+1
    else:
        pass
print(pos_pri)
print(pos_seg)
print(pos_ter)
    
    