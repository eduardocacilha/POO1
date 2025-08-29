contador = 0
n = int(input())
contador_maria = 0

while contador < n:
    nome = input().lower()
    nome2 = nome.split(' ')
    if 'maria' in nome2:
        contador_maria += 1
        contador += 1
    else:
        contador += 1
        
        
print(contador_maria)
    