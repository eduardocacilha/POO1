n, m = [int(x) for x in input().split()]
m_uplas = []

for _ in range(n):
    gols = input().split()
    tupla = tuple(int(x) for x in gols[:m])
    m_uplas.append(tupla)

fez_gol = 0
gol_all = 0

for i in range(n):
    for index in range(m):
        if m_uplas[i][index] > 0:
            fez_gol += 1
    if fez_gol < m:
        fez_gol = 0

gol_all = fez_gol//m
    
print(gol_all)
    
        