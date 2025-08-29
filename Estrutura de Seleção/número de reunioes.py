import math


data1 = int(input())
data2 = int(input())
data3 = int(input())



if data1 == data2 == data3:
    num_festas = 3
elif data1 == data2 != data3:
    num_festas = 2
elif data1 == data3 != data2:
    num_festas = 2
elif data2 == data3 != data1:
    num_festas = 2
elif data3 != data1 != data2:
    num_festas = 1
elif data2 != data3 != data1:
    num_festas = 1
else:
    num_festas = 1
    
print(num_festas)