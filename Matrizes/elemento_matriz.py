n = int(input())
p, q, r, s, x, y = [int(x) for x in input().split()]
i, j = [int(x) for x in input().split()]

i -= 1
j -= 1

resultado = 0

for k in range(n):
    a_ik = (p * (i + 1) + q * (k + 1)) % x
    b_kj = (r * (k + 1) + s * (j + 1)) % y
    resultado += a_ik * b_kj

print(resultado)