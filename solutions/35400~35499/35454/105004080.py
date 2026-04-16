def f(n):
    if n % 3 > 0:
        return 0
    
    return 2 ** (n // 3)

for _ in range(int(input())):
    n = int(input())
    print(f(n))
