a, b = map(int, input().split())

k = min(a, b)
a -= k
b -= k

ans = k * 10

if a >= 3:
    ans += (a // 3) * 10
    a %= 3
if a >= 2:
    ans += (a // 2) * 3
    a %= 2
ans += a

print(ans)