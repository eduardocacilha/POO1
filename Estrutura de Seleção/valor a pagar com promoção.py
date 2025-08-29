import math

a = float(input())
desconto_mil = a - 1000

if a >= 500 and a < 1000:
    valor_pago = (a*0.8) - (a*0.10)
elif a >= 1000:
    valor_pago = (a*0.8) - (a*0.10) - (0.15*desconto_mil)
else:
    valor_pago = (a*0.8)
    
print(f"{valor_pago:.2f}")