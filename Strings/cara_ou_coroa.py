while True:

    n = int(input())
    if n == 0:
        break

    contador_maria = 0
    contador_joao = 0


    cara_or_coroa = input().split()
    for letras in cara_or_coroa:
        if letras == '0':
            contador_maria += 1
            
        elif letras == '1':
            contador_joao += 1
            
            
            
            
    if contador_maria > contador_joao:
        print(f"Mary won {contador_maria} times and John won {contador_joao} times")
    else:
        print(f"John won {contador_joao} times and Mary won {contador_maria} times")
        
        