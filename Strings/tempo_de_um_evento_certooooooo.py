dia_ini = int(input())
tempo_inicio = input()

dia_fin = int(input())
tempo_final = input()

tempo_inicio = tempo_inicio.split(':')
tempo_final = tempo_final.split(':')

segundos_inicio = int(tempo_inicio[0]) * 3600 + int(tempo_inicio[1]) * 60 + int(tempo_inicio[2])
segundos_final = int(tempo_final[0]) * 3600 + int(tempo_final[1]) * 60 + int(tempo_final[2])

segundos_parciais = (dia_fin-dia_ini)*86400

segundos_totais = segundos_parciais + (segundos_final - segundos_inicio)

num_dias = segundos_totais // 86400
num_horas = (segundos_totais % 86400) // 3600
num_minutos = (segundos_totais % 3600) // 60
num_segundos = (segundos_totais % 3600) % 60

print(f"{num_dias} dia(s)")
print(f"{num_horas} hora(s)")
print(f"{num_minutos} minuto(s)")
print(f"{num_segundos} segundo(s)")
                  
                  