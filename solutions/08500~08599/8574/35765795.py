n, k, x, y = map(int, input().split())
l = [[*map(int, input().split())] for _ in range(n)]
cnt = 0
for a, b in l:
    if (x - a) * (x - a) + (y - b) * (y - b) > k * k:
        cnt += 1
print(cnt)
