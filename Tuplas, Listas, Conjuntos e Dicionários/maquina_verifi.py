lis_x = x1, x2, x3, x4, x5 = [int(x) for x in input().split()]
lis_y = y1, y2, y3, y4, y5 = [int(x) for x in input().split()]
compativel = 0
for i in range(len(lis_x)):
    if lis_y[i] == lis_x[i]:
        compativel = 'N'
        print(compativel)
        break
    else:
        compativel = 'Y'
        
    
    print(compativel)
    






