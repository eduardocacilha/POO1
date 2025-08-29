dicionario = {'joao': 24}


idade = dicionario.get('joao') # pega o valor referente a chave joao

nomes = dicionario.keys() # pega as chaves

idades = dicionario.values() # pega os valores


dicionario['joao'] = 39 #atualiza valor

print(dicionario)

dicionario.update({'joao': 25}) # atualiza valor

print(dicionario)

dicionario.pop("item") # remove um item do dicionario

dicionario.clear() # remove tudo

d[y] = d.get(y, 0) + 1 #adicionar +1 e se nao tiver valor é 0

