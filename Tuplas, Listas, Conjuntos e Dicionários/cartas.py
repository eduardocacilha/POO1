lis_car = [int(x) for x in input().split()]

lis_ord = sorted(lis_car)
lis_desord = sorted(lis_car, reverse=True)

if lis_car == lis_ord:
    print('C')
elif lis_car == lis_desord:
    print('D')
else:
    print('N')
    
