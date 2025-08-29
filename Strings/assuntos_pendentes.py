s = input()
s2 = s.replace(')))', '')
pendentes = abs(s2.count('(') - s2.count(')'))

if s2.count('(') == s2.count(')'):
    print('Partiu RU!')
else:
    print(f"Ainda temos {pendentes} assunto(s) pendente(s)!")