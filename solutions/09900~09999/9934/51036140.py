"""
[9934: 완전 이진 트리](https://www.acmicpc.net/problem/9934)

Tier: ??
Category: 트리, 순회
"""

d = [[] for i in range(11)]


def dfs(l, depth):
  if len(l) == 1:
    d[depth].append(l[0])
    return

  mid = len(l) // 2
  d[depth].append(l[mid])

  dfs(l[:mid], depth + 1)
  dfs(l[mid + 1:], depth + 1)


def solution():
  n = int(input())
  l = [*map(int, input().split())]

  dfs(l, 0)

  for i in range(n):
    print(" ".join([*map(str, d[i])]))


if __name__ == '__main__':
  solution()
