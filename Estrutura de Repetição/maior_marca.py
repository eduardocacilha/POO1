
n = int(input())
contador = 0

while contador < n:
     primeiro_salto = float(input())
     segundo_salto = float(input())
     terceiro_salto = float(input())
     x_competidor = input()
     if primeiro_salto > segundo_salto and primeiro_salto > terceiro_salto:
         maior_marca = primeiro_salto
     elif segundo_salto > primeiro_salto and segundo_salto > terceiro_salto:
             maior_marca = segundo_salto
     elif terceiro_salto > primeiro_salto and terceiro_salto > segundo_salto:
                 maior_marca = terceiro_salto
     if primeiro_salto > maior_marca:
        maior_marca = primeiro_salto
        nome_maior = x_competidor
     elif segundo_salto > maior_marca:
            maior_marca = segundo_salto
            nome_maior = x_competidor
     elif terceiro_salto > maior_marca:
            maior_marca = terceiro_salto
            nome_maior = x_competidor
     nome_maior = x_competidor
     contador += 1  
 
 
                
print(nome_maior)


    
     
    