n = int(input())
l = [*map(int, input().split())]
u, d = map(int, input().split())

ans = []

for i in l:
    if i == 1 and u > 0:
        ans.append('U')
        u -= 1
    elif i == 2 and d > 0:
        ans.append('D')
        d -= 1
    elif i == 3 and (u > 0 or d > 0):
        if u > 0:
            ans.append('U')
            u -= 1
        else:
            ans.append('D')
            d -= 1

if u > 0 or d > 0:
    print("NO")
else:
    print("YES")
    print("".join(ans))

