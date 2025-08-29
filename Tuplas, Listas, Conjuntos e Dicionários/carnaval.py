n = input().split(' ')
n_float = [float(nota) for nota in n]

n_float.sort()

nota = n_float[1] + n_float[2] + n_float[3]

print(f"{nota:.1f}")