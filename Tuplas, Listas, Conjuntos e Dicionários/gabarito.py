n_questoes = int(input())
r_desafortunado = input()
n_colegas = int(input())

respostas = [input() for _ in range(n_colegas)]

soma_notas = 0
for i in range(n_questoes):
    contagem = dict()
    for resposta in respostas:
        if resposta[i] != r_desafortunado[i]:
            resp = resposta[i]
            contagem[resp] = contagem.get(resp, 0) + 1
    soma_notas += max(contagem.values())
    
print(soma_notas)