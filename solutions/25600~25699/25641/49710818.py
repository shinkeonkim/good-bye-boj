"""
[25641: 균형 잡힌 소떡소떡](https://www.acmicpc.net/problem/25641)

Tier: ???
Category: 구현
"""


def solution():
  n = int(input())
  s = input()[::-1]

  ans = ""
  tmp = ""

  a, b = 0, 0
  for i in s:
    if i == 's':
      a += 1
    if i == 't':
      b += 1
    tmp += i

    if a == b:
      ans = tmp

  return ans[::-1]


if __name__ == '__main__':
  print(solution())
