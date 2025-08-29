while True:
    n = int(input())
    if n == 0:
        break

    tempo_cheg = [int(x) for x in input().split()]
    temp_tot = 0

    inicio = tempo_cheg[0]
    fim = inicio + 10

    for t in tempo_cheg[1:]:
        if t > fim:
            temp_tot += fim - inicio
            inicio = t
            fim = t + 10
        else:
            fim = t + 10

    temp_tot += fim - inicio
    print(temp_tot)