"""
[34646: Triple Jump](https://www.acmicpc.net/problem/34646)

Tier: Bronze 1
Category: math, ad_hoc, arithmetic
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

def is_makable(x, a, b, c):
  for i in range(0, 4):
    for j in range(0, min(3 - i, 3) + 1):
      for k in range(0, min(3 - i - j, 3) + 1):
        if i + j + k != 3:
          continue
        if x == a * i + b * j + c * k:
          return True
  
  return False

def solve():
  n = ii()
  l = sorted(mii())
  
  a = l[0] // 3
  c = l[-1] // 3
  
  for b in range(a, c + 1):
    if all([is_makable(x, a, b, c) for x in l]):
      print(a, b, c)
      return


if __name__ == "__main__":
  tc = 1
  for t in range(1, tc+1):
    ret = solve()
