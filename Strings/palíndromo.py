x = input().lower()
x1 = x.replace(' ', '')
x2 = x1.replace('-', '')
x3 = x2.replace(',', '')

if x3 == x3[::-1]:
    palindromo = True
else:
    palindromo = False
    
print(palindromo)

    



