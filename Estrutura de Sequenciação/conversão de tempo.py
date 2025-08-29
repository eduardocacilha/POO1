import math

tempo_total = int(input())
tempo_minutos = tempo_total%3600//60
tempo_horas = tempo_total//3600
tempo_segundos = (tempo_total%3600)%60

print(tempo_horas,":", tempo_minutos, ":", tempo_segundos) ## usar f string


