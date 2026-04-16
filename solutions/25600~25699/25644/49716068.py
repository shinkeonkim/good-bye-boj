"""
[25644: 최대 상승](https://www.acmicpc.net/problem/25644)

Tier: Bronze
Category: 그리디
"""


def solution():
  n = int(input())
  l = [*map(int, input().split())]

  mn = l[0]
  ans = 0

  for i in range(1, n):
    mn = min(mn, l[i])
    ans = max(ans, l[i] - mn)

  return ans


if __name__ == '__main__':
  print(solution())
