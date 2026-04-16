def diff(a, b): return sum([+(a[i] != b[i])for i in range(len(a))])
n = int(input())
s = input()
print(min(diff(s[i:i+5], "eagle") for i in range(n - 4)))
