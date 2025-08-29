n = int(input())
frase_pr = ''
for _ in range(n):
    frase = input().split()
    frase_limpa = list(set(frase))
    frase_or = sorted(frase_limpa)
    for i in frase_or:
        frase_pr += i + ' '
    print(frase_pr)
    frase = ''
    frase_limpa = ''
    frase_or = ''
    frase_pr = ''
        
    
    