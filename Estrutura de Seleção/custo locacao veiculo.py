import math

dias = int(input())
km_rodados = float(input())

km_pagos = km_rodados-60*dias


if km_pagos > 0:
    km_pagos = km_pagos*0.5
else:
    km_pagos = 0
    

dias_pagos = dias*45


custo_total = km_pagos + dias_pagos

print(custo_total)