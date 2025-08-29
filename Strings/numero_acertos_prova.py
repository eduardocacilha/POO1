gabarito = input()
respostas = input()
nota = 0
i = 0
contador = 0

while contador < len(gabarito):
    for letras in gabarito:
        if letras == respostas[i]:
            nota += 1
            i += 1
            contador += 1
        else:
            contador += 1

print(nota)

