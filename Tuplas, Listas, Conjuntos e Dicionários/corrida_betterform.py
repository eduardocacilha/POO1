n, m = [int(x) for x in input().split()]
tempos = []

for _ in range(n):
    tempos.append(sum([int(x) for x in input()
                       .split()]))   
tempo_pos = []

for i in range(n):
    tempo_pos.append((tempos[i], i+1))
    
tempo_pos.sort()

print(tempo_pos[0][1])
print(tempo_pos[1][1])
print(tempo_pos[2][1])
    