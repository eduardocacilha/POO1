while True:
    n, k = [int(x) for x in input().split()]
    if n == 0 and k == 0:
        break
    
    perguntas = input().split() 
    frequentes = {}
    mais_fre = 0 
    
    
    for num in perguntas:
        frequentes[num] = frequentes.get(num, 0) + 1
    
   
    for num, qtd in frequentes.items():
        if qtd >= k:
            mais_fre += 1
            
    print(mais_fre)