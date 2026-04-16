"""
[24586: Code Guessing](https://www.acmicpc.net/problem/24586)

Tier: Silver 5
Category: bruteforcing, case_work
"""


import sys
from math import sqrt, pi, sin, factorial, ceil, floor
from datetime import datetime, timedelta
from collections import deque, defaultdict, Counter
from itertools import permutations, combinations, product
from bisect import bisect_left, bisect_right
from heapq import heappush, heappop, heapify
from functools import reduce, lru_cache
from operator import itemgetter, attrgetter, mul, add, sub, truediv
from typing import List, Tuple, Dict, Set, Any, Union
from fractions import Fraction

SYS_INPUT = True
RECURSION_LIMIT = 10 ** 7
SET_RECURSION = False
BLANK = " "

if SET_RECURSION:
  sys.setrecursionlimit(RECURSION_LIMIT)

inp = lambda : sys.stdin.readline().rstrip() if SYS_INPUT else input()
mii = lambda : [*map(int,inp().split())]
mfi = lambda : [*map(float,inp().split())]
ii = lambda : int(inp())
fi = lambda : float(inp())
isplit = lambda : inp().split()
p = print

def gcd(a, b): return gcd(b, a % b) if b > 0 else a
def lcm(a, b): return a * b // gcd(a, b)
def near_integer(x): return int(x + 0.5) if x >= 0 else int(x - 0.5)
def round_up_half(n): return floor(n + 0.5)
def rotate90(l): return [''.join(x) for x in zip(*l[::-1])]
def transpose(matrix): return list(map(list, zip(*matrix)))
def arithmetic_seq_sum(a, n, d): return (a * n + n * (n - 1) * d  // 2)

# 가장 나이브하게 풀어볼까?
def solve():
  l = mii()
  c = 0
  
  crt = (1, 9)
  
  stats = []
  s = input()
  
  for u in s:
    if u == 'A':
      stats.append((l[c], l[c]))
      crt = (l[c], 9)
      c += 1
    else:
      stats.append(crt)
  
  cnt = 0
  
  ans = []

  for a in range(stats[0][0], stats[0][1] + 1):
    for b in range(stats[1][0], stats[1][1] + 1):
      for c in range(stats[2][0], stats[2][1] + 1):
        for d in range(stats[3][0], stats[3][1] + 1):
          if a < b < c < d:
            cnt += 1
            ans = [a, b, c, d]
  
  if cnt == 1:
    for i in range(4):
      if s[i] == 'B':
        print(ans[i], end=" ")
  else:
    print(-1)


if __name__ == "__main__":
  tc = 1
  for t in range(1, tc+1):
    ret = solve()
