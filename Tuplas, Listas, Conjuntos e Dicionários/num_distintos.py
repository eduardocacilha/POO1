a = int(input())
b = int(input())
c = int(input())
d = int(input())
list_num = [a, b, c , d]
num_dist = 0
num_dist_jafoi = 0

for i in range(3):
    if a == b == c == d:
        num_dist = 1
    elif list_num[i] != list_num[i+1] and list_num[i] != num_dist_jafoi:
        num_dist += 1
        num_dist_jafoi = list_num[i]
    
        
if list_num[-1] != list_num[0]:
        num_dist += 1
             
    
print(num_dist)


