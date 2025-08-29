def fibonacci_rec(n):
    if n <= 2:
        return 1
    else:
        return fibonacci_rec(n-1) + fibonacci_rec(n-2)
    
n = int(input())
print(fibonacci_rec(n))