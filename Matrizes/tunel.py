nl, nc = [int(x) for x in input().split()]

mat = [[x for x in input().split()] for _ in range(num_lim)]

for l in range(nl):
    for c in range(nc):
        if mat[l][c] != 'X':
            mat[l][c] = int(mat[l][c])
andou = ''
while True: 
    for nl, nc in ( (l-1,c), (l,c+1), (l+1,c), (l,c-1)):
        if nl in range(len(mat)) and nc in range(len(mat[0])) and mat[nl][nc] == 0:
            mat[l][c] += 1
            l = nl
            c = nc
            break
    else:
        break