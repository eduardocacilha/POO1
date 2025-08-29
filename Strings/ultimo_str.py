n = int(input())
i = 0

while n > i:
    s = list(input())
    if s[1].isupper() == True and s[0] != s[2]:
        saida = int(s[2]) - int(s[0])
        i+= 1
        print(saida)
    elif s[0] == s[2]:
        saida = int(s[0])*int(s[2])
        i+= 1
        print(saida)
    else:
        saida = int(s[0]) + int(s[2])
        i+= 1
        print(saida)
        
    
    
            