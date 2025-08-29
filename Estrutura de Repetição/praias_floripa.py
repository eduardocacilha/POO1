n = int(input())  

maior_distancia = 0
praia_mais_distante = ""
soma_distancias = 0
quantas_entre_15_e_20 = 0

contador = 0

while contador < n:
    praia, distancia = input().split(';')
    distancia = int(distancia)

   
    if distancia > maior_distancia:
        maior_distancia = distancia
        praia_mais_distante = praia

    
    if 15 <= distancia <= 20:
        quantas_entre_15_e_20 += 1

  
    soma_distancias += distancia

    contador += 1


media = round(soma_distancias / n, 1)


print(f"{praia_mais_distante};{quantas_entre_15_e_20};{media}")