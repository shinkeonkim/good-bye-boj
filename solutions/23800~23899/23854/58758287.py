a = int(input())
b = int(input())

if abs(a - b) % 3 != 0:
    print(-1)
else:
    if a == b:
        print(0, a, 0)
    elif a > b:
        print((a - b) // 3, b, 0)
    else:
        print(0, a, (b - a) // 3)