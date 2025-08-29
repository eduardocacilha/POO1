n = int(input())  
lista_nomes = []

for _ in range(n):  
    nome = input().strip()  
    lista_nomes.append(nome)

n2 = int(input())  
lista_nomes2 = []

for _ in range(n2):  
    nome2 = input().strip()  
    lista_nomes2.append(nome2)
    
lista_desord = lista_nomes + lista_nomes2
lista_ord = sorted(lista_desord)

for nomes in lista_ord:
    print(nomes)








