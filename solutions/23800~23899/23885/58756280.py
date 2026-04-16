input()
a, b = map(int, input().split())
c, d = map(int, input().split())

print("YES" if abs(abs(a - c) - abs(b - d)) % 2 == 0 else "NO")