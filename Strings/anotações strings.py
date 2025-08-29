nome = 'Eduardo Cacilha Steinbach'
print(len(nome)) #O tamanho da string

print(nome[0]) # primeira letra

print(nome[0:7]) ## as 7 primeiras letras

print(nome[::-1]) ## inverte as letras

print(nome.upper()) #Todas as letras maiusculas

print(nome.lower()) # todas as letras minusculas

print(nome.replace(' ', '')) # tira os espaços

print(nome.split(' ')) #separa a string em partes a partir do critério espaço

# printando cpf com formatação somente com numeros
cpf = '140.717.729-05'

cpf1 = cpf.split('.')

print(cpf1)

cpf2 = cpf1[-1].split('-')

print(cpf2)

print(cpf1[0:2] + cpf2)

# modo mais facil

cpf_num = cpf.replace('.', '-').split('-')
print(cpf_num)

nome2 = '      Eduardo'
print(nome2.strip())

print('cacilha' in nome)

nome = ["Eduardo", "Cacilha", "Steinbach"]
print(*nome)

saida = Eduardo Cacilha Steinbach

#função join para unir a saida

'#criterio'.join()



