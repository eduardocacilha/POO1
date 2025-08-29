n = float(input())
import math
if n > 0:
    sinal = '+'
else:
    sinal = '-'
    n = abs(n)

potencia = math.floor(math.log(n, 10))
mantissa = n / 10 ** potencia

print(f"{sinal}{mantissa:.4f}E+0{potencia}")
