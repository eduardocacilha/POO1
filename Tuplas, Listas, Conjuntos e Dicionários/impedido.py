while True:
    a, d = [int(x) for x in input().split()]
    if a == 0 and d == 0:
        break

    d_ata = [int(x) for x in input().split()]
    
    d_def = [int(x) for x in input().split()]
    
    atacante_prox = min(d_ata)
    if d > 2:
        penul_d = d_def.pop(d_def.index(min(d_def)))
    else:
        penul_d = d_def[1]

    if atacante_prox < penul_d:
        print('Y')
    else:
        print('N')
    
    