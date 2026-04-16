input()
s = {0: 32, 1: 16, 2: 8, 4: 4, 8: 2, 16: 1}
print(sum([s[i] for i in [*map(int, input().split())]]) / 16)
