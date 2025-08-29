x = input().lower()
y = input().lower()


if len(x) != len(y):
    eh_anagrama = False
elif x == y:
    eh_anagrama = False
else:
    eh_anagrama = True
    for letra in x:
        if x.count(letra) != y.count(letra):
            eh_anagrama = False
            break
    
print(eh_anagrama)
    
    
    
    
    
