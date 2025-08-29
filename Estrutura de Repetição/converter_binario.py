n = int(input())

binario = ""

if n == 0:
    binario = "0"
else:
    while n > 0:
        resto = n % 2  # Obtém o resto da divisão por 2
        binario = str(resto) + binario  # Adiciona o bit à esquerda
        n = n // 2  # Atualiza o valor de n para continuar a divisão

print(binario)