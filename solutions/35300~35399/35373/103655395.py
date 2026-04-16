n = int(input())
d = {'S': 0, 'M': 0, 'L': 0}

for _ in range(n):
    a, b = input().split()
    b = int(b)
    d[a] += b

ans = d['S'] // 6 + int((d['S'] % 6) > 0)
ans += d['M'] // 8 + int((d['M'] % 8) > 0)
ans += d['L'] // 12 + int((d['L'] % 12) > 0)

print(ans)
