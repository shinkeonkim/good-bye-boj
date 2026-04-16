n = int(input())
scores = [*map(int, input().split())]
x, y = map(int, input().split())

print(x * n // 100, sum([1 for i in scores if i >= y]))
