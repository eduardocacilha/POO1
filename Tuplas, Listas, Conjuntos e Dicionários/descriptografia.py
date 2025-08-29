alf_nor = input()
alf_cif = input().lower()
msg = input().lower()
frase = ''
decifragem = dict(zip(alf_cif, alf_nor))

for letra in msg:
    if letra in decifragem:
         frase += decifragem.get(letra, letra)   
    else:
        frase += decifragem.get(letra, letra) # mantem espaços e !

print(frase)
