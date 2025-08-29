numeros_romanos = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}
soma = 0
numero_romano = input()
for i in range(len(numero_romano)-1):
    dr1 = numeros_romanos.get(numero_romano[i])
    dr2 = numeros_romanos.get(numero_romano[i+1])
    if dr1 >= dr2:
        soma += dr1
    else:
        soma -= dr1
    
    
soma += numeros_romanos.get(numero_romano[-1])
    
print(soma)

    