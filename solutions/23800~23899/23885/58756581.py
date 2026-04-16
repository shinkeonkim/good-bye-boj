input()
a, b = map(int, input().split())
c, d = map(int, input().split())

print("YES" if (a + b) % 2 == (c + d) % 2 else "NO")