contador = 0
n = int(input())
contador_maria = 0

while contador < n:
    nome = input().lower()
    if 'maria ' in nome:
        contador_maria += 1
        contador += 1
    else:
        contador += 1
        
        
print(contador_maria)
    
