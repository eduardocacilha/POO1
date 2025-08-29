import math

nota_quebrada = float(input())
nota_redonda = int(nota_quebrada)
fracao = abs(nota_quebrada - nota_redonda)



if fracao < 0.25:
   nota_final = nota_redonda
elif fracao < 0.75:
    nota_final = nota_redonda + 0.5
else:
    nota_final = nota_redonda + 1


print(nota_final)



    
    



