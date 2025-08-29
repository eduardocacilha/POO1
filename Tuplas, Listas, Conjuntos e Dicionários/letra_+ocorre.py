n = input().upper()
n1 = n.replace(' ', '')
conta_i = {}
for letra in n1:
    conta_i[letra] = conta_i.get(letra, 0) + 1

print(max(conta_i, key = conta_i.get))
