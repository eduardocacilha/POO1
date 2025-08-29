x = input()
soma = 0
x_novo1 = x.replace('.', '')
x_novo2 = x_novo1.replace('-', '')
peso = len(x_novo2)

for i in range(len(x_novo2)-1):
    soma += int(x_novo2[i])*peso
    peso -= 1
dv = 11 - soma % 11
if dv >= 10:
    dv = 0
    
print(dv == int(x_novo2[-1]))
