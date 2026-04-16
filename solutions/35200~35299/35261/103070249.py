"""
[35261: 피갤컵 들어왔으면 이 글부터 봐라](https://www.acmicpc.net/problem/35261)

Tier: Bronze 3
Category: string, bruteforcing
"""

def diff(a, b): return sum([+(a[i] != b[i])for i in range(len(a))])
n = int(input())
s = input()
print(min(diff(s[i:i+5], "eagle") for i in range(n - 4)))
